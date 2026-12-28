"""Keep running download totals for each dictionary, and publish new ZIPs to Releases.

GitHub counts downloads only for release files, and forgets the count when a release file is
deleted or replaced. This script therefore

  publish  copies ZIPs from the repository root that manifest.json links to into a release
           and points manifest.json at the release file (the root file stays, so old links work);
  count    saves the count of every release file ever seen in stats/state.json and writes
           stats/README.md and stats/history.csv. Totals add up all versions of a dictionary.

Needs only Python and the `gh` command.
"""
import csv
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.parse

REPO = os.environ.get("GITHUB_REPOSITORY", "MarshNg/yomilens-dictionaries")
MANIFEST = "manifest.json"
STATE = "stats/state.json"
HISTORY = "stats/history.csv"
REPORT = "stats/README.md"


def run(*args):
    return subprocess.run(args, check=True, stdout=subprocess.PIPE, encoding="utf-8").stdout


def now():
    return datetime.datetime.now(datetime.timezone.utc)


def read_json(path, default=None):
    if default is not None and not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")


def load_state():
    return read_json(STATE, {"dictionaries": {}, "files": {}, "root": {}})


def file_name(url):
    return urllib.parse.unquote(url).rsplit("/", 1)[-1]


def fetch_releases():
    releases, page = [], 1
    while True:
        batch = json.loads(run("gh", "api", f"repos/{REPO}/releases?per_page=100&page={page}"))
        releases += batch
        if len(batch) < 100:
            return releases
        page += 1


# --- publish ---------------------------------------------------------------------------------

def root_zips():
    """{name: git blob id} of the ZIPs in the repository root."""
    zips = {}
    for line in run("git", "-c", "core.quotePath=false", "ls-files", "-s").splitlines():
        info, path = line.split("\t", 1)
        if "/" not in path and path.lower().endswith(".zip"):
            zips[path] = info.split()[1]
    return zips


def files_to_publish(manifest, root, seen):
    """Linked root ZIPs, and released ones whose root ZIP was changed since the last run."""
    raw = re.compile(r"https://(github\.com/%s/(raw|blob)|raw\.githubusercontent\.com/%s)/"
                     % (re.escape(REPO), re.escape(REPO)), re.I)
    todo = {}
    for entry in manifest:
        name = file_name(entry["url"])
        if name in root and (raw.match(entry["url"]) or (name in seen and seen[name] != root[name])):
            todo.setdefault(name, []).append(entry["url"])
    return todo


def publish():
    with open(MANIFEST, encoding="utf-8") as f:
        text = f.read()
    state = load_state()
    root = root_zips()
    todo = files_to_publish(json.loads(text), root, state["root"])
    if todo:
        tag = "files-" + now().strftime("%Y%m%d-%H%M%S")
        # A draft first: nobody sees the release until every file is in it.
        run("gh", "release", "create", tag, *sorted(todo), "--repo", REPO, "--draft", "--latest=false",
            "--title", "Dictionary files " + now().strftime("%Y-%m-%d"),
            "--notes", "Dictionary ZIPs for the YomiLens download list. Licenses: see the LICENSES folder.")
        draft = next(r for r in fetch_releases() if r["tag_name"] == tag)
        sizes = {a["name"]: a["size"] for a in draft["assets"] if a["state"] == "uploaded"}
        for name in todo:
            if sizes.get(name) != os.path.getsize(name):
                raise SystemExit(f"{name}: upload is incomplete, manifest.json was not changed")
        run("gh", "release", "edit", tag, "--repo", REPO, "--draft=false", "--latest=false")
        for name, urls in todo.items():
            new = f"https://github.com/{REPO}/releases/download/{tag}/{urllib.parse.quote(name)}"
            for old in urls:
                text = text.replace(json.dumps(old), json.dumps(new))
            print("published", name)
        json.loads(text)
        with open(MANIFEST, "w", encoding="utf-8") as f:
            f.write(text)
    state["root"] = root
    write_json(STATE, state)


# --- count -----------------------------------------------------------------------------------

def is_dictionary(name):
    return name.lower().endswith(".zip") and not name.lower().endswith("-source.zip")


def update_state(state, manifest, releases):
    for entry in manifest:
        known = state["dictionaries"].setdefault(entry["id"], {"title": "", "files": []})
        known["title"] = entry["title"]
        name = file_name(entry["url"])
        if name not in known["files"]:
            known["files"].append(name)
    for release in releases:
        if release.get("draft"):
            continue
        for asset in release["assets"]:
            if is_dictionary(asset["name"]):
                # Kept for good, so a deleted or replaced file still counts.
                old = state["files"].get(str(asset["id"]), {})
                state["files"][str(asset["id"])] = {
                    "name": asset["name"], "release": release["tag_name"],
                    "downloads": max(asset["download_count"], old.get("downloads", 0))}


def totals(state):
    owner = {name: key for key, d in state["dictionaries"].items() for name in d["files"]}
    result = {key: 0 for key in state["dictionaries"]}
    for f in state["files"].values():
        key = owner.get(f["name"], f["name"])
        result[key] = result.get(key, 0) + f["downloads"]
    return result


def read_history():
    if not os.path.exists(HISTORY):
        return []
    with open(HISTORY, encoding="utf-8", newline="") as f:
        return [(r["date"], r["id"], int(r["total"])) for r in csv.DictReader(f)]


def update_history(rows, today, total):
    """One row per dictionary and day, only on days when its total changed."""
    rows = [r for r in rows if r[0] != today]
    last = {key: count for _, key, count in rows}
    rows += [(today, key, count) for key, count in sorted(total.items()) if last.get(key) != count]
    return rows


def gained(rows, total, today, days):
    """Downloads in the last days, or None when counting began later than that."""
    start = (datetime.date.fromisoformat(today) - datetime.timedelta(days=days)).isoformat()
    if not rows or rows[0][0] > start:
        return None
    before = {key: count for date, key, count in rows if date <= start}
    return {key: count - before.get(key, 0) for key, count in total.items()}


def report(state, manifest, rows, total, today):
    week, month = gained(rows, total, today, 7), gained(rows, total, today, 30)
    listed = {entry["id"] for entry in manifest}

    def cell(gain, key=None):
        return "–" if gain is None else str(sum(gain.values()) if key is None else gain[key])

    lines = ["# Dictionary downloads", "",
             f"Updated {today} (UTC). This page is made by a daily job; do not edit it.", "",
             "Totals add up all versions of a dictionary. They include people downloading an update again, "
             "and tests. Downloads of files straight from the repository are not counted by GitHub, so "
             "dictionaries that used to be there are counted only from 2026-12-28.", "",
             "| Dictionary | Total | Last 7 days | Last 30 days |", "|---|---:|---:|---:|",
             f"| **All dictionaries** | **{sum(total.values())}** | **{cell(week)}** | **{cell(month)}** |"]

    def title(key):
        name = state["dictionaries"].get(key, {}).get("title", key).replace("|", "\\|")
        return name if key in listed else name + " (no longer listed)"

    for key, count in sorted(total.items(), key=lambda t: (-t[1], title(t[0]).lower())):
        lines.append(f"| {title(key)} | {count} | {cell(week, key)} | {cell(month, key)} |")
    return "\n".join(lines) + "\n"


def count(releases=None, today=None):
    today = today or now().date().isoformat()
    manifest = read_json(MANIFEST)
    state = load_state()
    update_state(state, manifest, fetch_releases() if releases is None else releases)
    total = totals(state)
    rows = update_history(read_history(), today, total)
    write_json(STATE, state)
    with open(HISTORY, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("date", "id", "total"))
        writer.writerows(rows)
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write(report(state, manifest, rows, total, today))
    print(sum(total.values()), "downloads,", len(total), "dictionaries")


if __name__ == "__main__":
    {"publish": publish, "count": count}[sys.argv[1]]()

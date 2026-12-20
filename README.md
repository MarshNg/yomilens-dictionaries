<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img src="assets/banner-light.png" alt="YomiLens, popup dictionary for Anki: a black cat with a magnifying glass" width="640">
  </picture>
</p>

# YomiLens Dictionaries

Dictionary packages for **YomiLens Popup Dictionary**, an Anki add-on that opens a fast popup lookup while reviewing cards.

This repository is used as the download source for the add-on's built-in dictionary manager. The files here are packaged in Yomitan/Yomichan-compatible ZIP format so they can be imported directly into YomiLens.

## Features

Hover a word on your card while holding Shift, or select it and press your trigger key. What the popup shows depends on the dictionaries you install.

### Japanese

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/ja-lookup.png" alt="Popup for 食べる opened from 食べられなかった"><br><b>Finds the dictionary form</b><br>食べられなかった opens 食べる, with pitch accent and whether you already know the word.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/ja-kanji.png" alt="Kanji tab for 薬"><br><b>Kanji tab</b><br>Stroke order, readings, meanings, components, and words that use the kanji.</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/ja-examples.png" alt="Example sentences from the user's own cards"><br><b>Sentences from your own cards</b><br>See where you have met the word before, in any conjugated form.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/ja-write.png" alt="Writing tab for 勉強"><br><b>Writing tab</b><br>Open the characters of a word to watch and practise writing them.</td>
</tr>
</table>

### Medicine

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/med-femur.png" alt="Illustrated medical entry for femur"><br><b>Illustrated definitions</b><br>Medical terms on your cards are underlined, and many entries have pictures.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/med-symptom.png" alt="Signs and symptoms entry for tachycardia"><br><b>Signs and symptoms</b><br>Plain-language names, Chinese and Japanese terms, and links to related findings.</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/med-pneumonia.png" alt="MedlinePlus entry for pneumonia"><br><b>Health topics</b><br>Easy-to-read explanations from MedlinePlus.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/nested.png" alt="A second popup for lungs on top of the pneumonia popup"><br><b>Popups inside popups</b><br>Look up a word inside a definition without losing your place.</td>
</tr>
</table>

### Chinese, Korean, and Tarot

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/zh-word.png" alt="Popup for 学习 with HSK and TOCFL levels"><br><b>Chinese</b><br>Tone colours, HSK, TOCFL and TBCL levels, word frequency, and underlined idioms.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/ko-word.png" alt="Popup for 배우다 opened from 배우고"><br><b>Korean</b><br>Conjugated forms open the dictionary form.</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/tarot.png" alt="Tarot entry for The Hermit"><br><b>Tarot</b><br>Card pictures with meanings.</td>
</tr>
</table>

### Sidebar, Wikipedia, and Word Status

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/sidebar.png" alt="Lookup sidebar with a Japanese sentence split into words"><br><b>Lookup sidebar</b><br>Paste a sentence and click any word, without covering your card.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/wiki.png" alt="Wikipedia article on the femur inside the popup"><br><b>Wikipedia in the popup</b><br>Read the article without leaving Anki.</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top"><img src="assets/screenshots/features/set-words.png" alt="Words and Chinese page in Settings"><br><b>Word status and underlines</b><br>Choose when a word counts as known, and which terms are underlined on your cards.</td>
<td width="50%" valign="top"><img src="assets/screenshots/features/set-dictionaries.png" alt="Dictionaries page in Settings"><br><b>Download dictionaries in Settings</b><br>Install the dictionaries in this repository with one click.</td>
</tr>
</table>

### Themes

<img src="assets/screenshots/features/themes.png" alt="Six of the popup themes, light and dark">

## Available Dictionaries

| File | Language | Description |
|---|---|---|
| `cedict-en.zip` | Chinese -> English | CC-CEDICT Chinese-English dictionary |
| `cedict-fr.zip` | Chinese -> French | CFDICT Chinese-French dictionary |
| `cedict-vi.zip` | Chinese -> Vietnamese | CVDICT Chinese-Vietnamese dictionary |
| `HanViet.Final.zip` | Chinese -> Vietnamese | Han-Viet dictionary package |
| [`moe-concised.zip`, `moe-revised.zip`, `moe-idioms.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/moe-v1.0) (in Releases) | Chinese -> Chinese | Dictionaries of the Ministry of Education, Taiwan |
| `en-en-dict.zip` | English -> English | English dictionary with definitions and IPA data |
| `en-vi-dict.zip` | English -> Vietnamese | English-Vietnamese dictionary |
| `jitendex.zip` | Japanese -> English | Jitendex Japanese-English dictionary |
| `JMdict_english.zip` | Japanese -> English | JMdict Japanese-English dictionary |
| `JMnedict.zip` | Japanese names | JMnedict proper-name dictionary |
| `KANJIDIC_english.zip` | Japanese kanji | KANJIDIC kanji readings and English meanings |
| `KANJIDIC_french.zip` | Japanese kanji | KANJIDIC kanji readings and French meanings |
| `KANJIDIC_vietnamese.zip` | Japanese kanji | Hán-Việt readings and Vietnamese meanings from KanjiDictVN |
| `kanjium_pitch_accents.zip` | Japanese pitch accent | Kanjium pitch accent metadata for Japanese terms |
| [`krdict-ko-vi.zip`, `krdict-ko-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/krdict-v1.0) (in Releases) | Korean -> Vietnamese, English | Korean learners' dictionary with examples and levels |
| [`wiktionary-*-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/wiktionary-v1.0) (in Releases) | French, German, Spanish, Russian, Italian, Portuguese, Thai, Indonesian -> English | Wiktionary dictionaries |
| [`wiktionary-fr-vi.zip`, `wiktionary-ru-vi.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/wiktionary-v1.0) (in Releases) | French, Russian -> Vietnamese | Short entries from Vietnamese Wiktionary |

### Medicine

| File | Language | Description |
|---|---|---|
| [`medical-en-illustrated.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.0) (in Releases) | English -> English | Illustrated medical dictionary with definitions and pictures |
| [`hpo-symptoms.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.3) (in Releases) | English, Simplified Chinese, Japanese -> English | Signs and symptoms with definitions and plain-language names |
| [`medlineplus-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.3) (in Releases) | English -> English | Health topics explained in easy English |
| [`medical-vi.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.1) (in Releases) | Vietnamese, English -> Vietnamese | Vietnamese medical dictionary with pictures |
| [`medical-en-zhtw.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.1) (in Releases) | English <-> Traditional Chinese | Official Taiwanese medical, anatomy and pharmacy terms |
| [`icd10-zhtw-en.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.2) (in Releases) | Traditional Chinese <-> English | Official Taiwanese ICD-10-CM disease names |
| [`tfda-medicines.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/medical-v1.2) (in Releases) | Chinese, English -> Chinese | Medicines licensed in Taiwan |

### Tarot

| File | Language | Description |
|---|---|---|
| [`tarot-vietnamese.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/tarot-v1.0) (in Releases) | Vietnamese, English, Chinese -> Vietnamese | 78 cards with pictures, meanings, picture details, symbols and spreads |
| [`tarot-english.zip`](https://github.com/MarshNg/yomilens-dictionaries/releases/tag/tarot-v1.0) (in Releases) | English -> English | The same in English, with the original words of Waite and Book T on each card |

## How to Use

### From YomiLens

1. Open Anki.
2. Go to **Tools -> YomiLens Settings**.
3. Open the **Dictionaries** tab.
4. Choose a dictionary and click **Download**.
5. Enable the language you want in the **General** tab.
6. Review a card, select a word, and the popup will look it up.

### Manual Import

You can also download any ZIP file from this repository and import it manually:

1. Open **Tools -> YomiLens Settings**.
2. Go to **Dictionaries**.
3. Click **Import ZIP**.
4. Select the downloaded dictionary ZIP.

## Manifest

`manifest.json` lists the dictionaries shown inside the YomiLens download manager. Each entry contains:

- `id`: stable dictionary identifier
- `title`: display name
- `description`: short summary shown in the add-on
- `url`: download URL
- `size_mb`: approximate package size
- `lang`: language code used for grouping

## Credits and Licenses

These packages are built from open dictionary projects and community-maintained datasets. Please preserve the original credits and licenses when redistributing.

### Chinese Dictionaries

- **CC-CEDICT Chinese-English**: CC-CEDICT / MDBG contributors, licensed under CC BY-SA 4.0.
- **CFDICT Chinese-French**: CFDICT / Chine Informations, licensed under CC BY-SA 3.0.
- **CVDICT Chinese-Vietnamese**: CVDICT / Phong Phan, licensed under CC BY-SA 4.0.
- Chinese EN/VI/FR source data was prepared from the LingLook dictionary data project.

### Japanese Dictionaries

- **JMdict**, **JMnedict**, and **KANJIDIC** are maintained by the Electronic Dictionary Research and Development Group (EDRDG) and used under the EDRDG license.
- Yomitan-ready JMdict/JMnedict/KANJIDIC packages are from the Yomidevs dictionary build projects and conversion tooling.
- **Jitendex** is based on JMdict/EDRDG data and distributed by the Jitendex project (© Stephen Kraus) under CC BY-SA 4.0. Example sentences are from [Tatoeba](https://tatoeba.org/) (CC BY 2.0 FR).
- **KANJIDIC Vietnamese** is distributed by [KanjiDictVN](https://github.com/trungnt2910/KanjiDictVN). Its generator is MIT-licensed; the package credits KANJIDIC/EDRDG and Vietnamese readings and meanings from [Từ điển Hán Nôm](https://hvdic.thivien.net/).
- **Kanjium Pitch Accents** is generated by toasted-nutbread from Kanjium data and is distributed under CC BY-SA 4.0. The pitch accent notation and other additions were provided by Uros O. through the [Kanjium database](https://github.com/mifunetoshiro/kanjium). The Yomitan package generator is available at [toasted-nutbread/yomichan-pitch-accent-dictionary](https://github.com/toasted-nutbread/yomichan-pitch-accent-dictionary).

### Why JPDB Frequency Is Not Mirrored Here

The upstream JPDB v2.2 package is publicly downloadable, but neither the package repository nor the scraped JPDB dataset currently states a redistribution license. YomiLens therefore does not mirror that ZIP. Users may still import a copy obtained from its upstream source manually with **Import ZIP**.

### English Dictionaries

- **English Dictionary (EN->EN)** combines Open English WordNet, MongoDB english-words-definitions, and ipa-dict data.
- **English-Vietnamese Dictionary (EN->VI)** uses data from the Free Vietnamese Dictionary Project by Ho Ngoc Duc.
- **Illustrated Medical Dictionary (EN)** uses definitions from MeSH 2027, courtesy of the U.S. National Library of Medicine, and pictures from Wikimedia Commons. Every picture keeps its own free licence; see [LICENSES/medical-en-illustrated.md](LICENSES/medical-en-illustrated.md).
- **Medical Terms English–Traditional Chinese** uses open data from the National Academy for Educational Research, Taiwan; see [LICENSES/medical-en-zhtw.md](LICENSES/medical-en-zhtw.md).
- **Từ điển y khoa tiếng Việt** uses Vietnamese Wikipedia (CC BY-SA 4.0), Wikidata, MeSH 2027 and Wikimedia Commons; see [LICENSES/medical-vi.md](LICENSES/medical-vi.md).
- **ICD-10-CM 2023 Chinese–English** uses open data from the National Health Insurance Administration, Taiwan; see [LICENSES/icd10-zhtw-en.md](LICENSES/icd10-zhtw-en.md).
- **Taiwan Medicines** uses open data from the Taiwan Food and Drug Administration; see [LICENSES/tfda-medicines.md](LICENSES/tfda-medicines.md).
- **Signs and Symptoms (HPO)**: this product is using the Human Phenotype Ontology (version 2026-12-09), http://www.human-phenotype-ontology.org ; see [LICENSES/hpo-symptoms.md](LICENSES/hpo-symptoms.md).
- **MedlinePlus Health Topics** are courtesy of MedlinePlus from the National Library of Medicine; see [LICENSES/medlineplus-en.md](LICENSES/medlineplus-en.md).
- **教育部 dictionaries** are by the Ministry of Education, Taiwan (CC BY-ND 3.0 TW), with the wording unchanged; see [LICENSES/moe-taiwan.md](LICENSES/moe-taiwan.md).

### Korean and Other Languages

- **한국어기초사전 (Korean–Vietnamese, Korean–English)** is by the National Institute of Korean Language, licensed under CC BY-SA 2.0 KR; see [LICENSES/krdict.md](LICENSES/krdict.md).
- **Wiktionary dictionaries** are by Wiktionary contributors, licensed under CC BY-SA 4.0, via Kaikki and wiktionary-to-yomitan; see [LICENSES/wiktionary.md](LICENSES/wiktionary.md).

### Tarot

- **Tarot (Vietnamese, English)** uses public-domain pictures and books (Rider-Waite-Smith 1909, Marseille, Sola Busca; A. E. Waite, Book T, Papus) and the MIT-licensed Tarotoo dataset; see [LICENSES/tarot.md](LICENSES/tarot.md).

### Yomitan

YomiLens uses dictionary formats, language logic, and ideas inspired by the Yomitan ecosystem.

Special thanks to the [Yomitan project](https://github.com/yomidevs/yomitan) and the [Yomitan contributors](https://github.com/yomidevs/yomitan?tab=readme-ov-file#contributing) for building and maintaining the modern popup dictionary tooling that made this workflow possible.

### AI Assistants

YomiLens is made by [MarshNg](https://github.com/MarshNg) with help from [ChatGPT (Codex)](https://github.com/codex) and [Claude](https://github.com/claude).

## Related Links

- [Yomitan](https://github.com/yomidevs/yomitan)
- [Yomitan Import](https://github.com/yomidevs/yomitan-import)
- [Yomidevs JMdict Yomitan builds](https://github.com/yomidevs/jmdict-yomitan)
- [EDRDG](https://www.edrdg.org)
- [Jitendex](https://jitendex.org)
- [CC-CEDICT](https://cc-cedict.org)

## Support

If these dictionaries or YomiLens help your study workflow, you can support the project here:

[ko-fi.com/marshnguyen](https://ko-fi.com/marshnguyen)

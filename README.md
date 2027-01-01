<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img src="assets/banner-light.png" alt="YomiLens, popup dictionary for Anki: a black cat with a magnifying glass" width="640">
  </picture>
</p>

# YomiLens Dictionaries

This repository stores the dictionary files that [YomiLens](https://github.com/MarshNg/Yomilens), a popup dictionary for Anki, downloads.

## Features

Screenshots, the list of dictionaries, and instructions are now in the **[main YomiLens repository](https://github.com/MarshNg/Yomilens#features)**.

## Files

- The dictionaries in the download list are in [Releases](https://github.com/MarshNg/yomilens-dictionaries/releases), where GitHub counts downloads.
- To add or update one, put its ZIP file in the root of this repository and link to it in `manifest.json`. A job then copies it to Releases and changes the link. Please keep the ZIP files in the root: older links use them.
- [Download counts](stats/README.md) are updated daily and add up all versions of a dictionary.

All are Yomitan/Yomichan ZIP files. To install them, use **Tools -> YomiLens Settings -> Dictionaries**, as described in [How to Use](https://github.com/MarshNg/Yomilens#how-to-use).

## Manifest

`manifest.json` lists the dictionaries shown inside the YomiLens download manager. Each entry contains:

- `id`: stable dictionary identifier
- `title`: display name
- `description`: short summary shown in the add-on
- `url`: download URL
- `size_mb`: approximate package size
- `lang`: section in the download list: a language code, or a subject (`medicine`, `science`, `humanities`, `astrology`, `tarot`). Older versions of YomiLens show a subject they do not know under its code in capitals, so use a readable word

## Credits and Licenses

These packages are built from open dictionary projects and community-maintained datasets. Please preserve the original credits and licenses when redistributing.

### Chinese Dictionaries

- **CC-CEDICT Chinese-English**: CC-CEDICT / MDBG contributors, licensed under CC BY-SA 4.0.
- **CFDICT Chinese-French**: CFDICT / Chine Informations, licensed under CC BY-SA 3.0.
- **CVDICT Chinese-Vietnamese**: CVDICT / Phong Phan, licensed under CC BY-SA 4.0.
- **Cantonese–English (CC-Canto)** uses CC-Canto and the CC-CEDICT Cantonese Readings by Pleco Software (CC BY-SA 3.0); see [LICENSES/cantonese.md](LICENSES/cantonese.md).
- **Buddhist Terms (ZH–EN)** is adapted from the NTI Reader by Fo Guang Shan 佛光山 (CC BY-SA 3.0); see [LICENSES/buddhist-terms-zh-en.md](LICENSES/buddhist-terms-zh-en.md).
- **Chinese Offices (ZH–EN)** is adapted from the China Biographical Database (CC BY-NC-SA 4.0, **noncommercial use only**); see [LICENSES/chinese-offices-zh-en.md](LICENSES/chinese-offices-zh-en.md).
- **Art & Archaeology (EN)**: John W. Mollett, *An Illustrated Dictionary of Words used in Art and Archæology*, 1883 (public domain in the United States); see [LICENSES/art-archaeology-en.md](LICENSES/art-archaeology-en.md).
- **Hobson-Jobson (EN)**: Yule and Burnell, *Hobson-Jobson*, 1903 edition (public domain in the United States); see [LICENSES/hobson-jobson-en.md](LICENSES/hobson-jobson-en.md).
- **事物紀原 Origins of Things (ZH–EN)**: adapted from the [Kanseki Repository](https://github.com/kanripo/KR3k0014) (CC BY-SA 4.0); see [LICENSES/shiwu-jiyuan-zh-en.md](LICENSES/shiwu-jiyuan-zh-en.md).
- **Bible People (EN, tên tiếng Việt)** is adapted from the STEP Bible proper-name data, [STEPBible.org](https://www.stepbible.org) (CC BY 4.0), and three 19th-century Bible dictionaries (public domain; digital text by NEUU, CC BY 4.0); see [LICENSES/bible-people-en-vi.md](LICENSES/bible-people-en-vi.md).
- **Greek & Roman Mythology (EN)**: Gayley, *The Classic Myths*, 1911, with Ellis, Preston, Carleton and Lemprière (public domain in the United States); see [LICENSES/greek-roman-mythology-en.md](LICENSES/greek-roman-mythology-en.md).
- **Norse Mythology (EN)**: Anderson, 1875 and 1879, Bellows, 1923, and Guerber, 1909 (public domain in the United States); see [LICENSES/norse-mythology-en.md](LICENSES/norse-mythology-en.md).
- **Egyptian Mythology (EN)**: Spence, *Myths and Legends of Ancient Egypt*, 1915, and Champollion, *Panthéon égyptien*, 1823–25 (public domain in the United States); see [LICENSES/egyptian-mythology-en.md](LICENSES/egyptian-mythology-en.md).
- **中國神話 Chinese Mythology (ZH–EN)**: Werner, *Myths and Legends of China*, 1922, with Mackenzie, 1923, 新刻山海經圖, 1593, and old Chinese books (public domain in the United States); see [LICENSES/chinese-mythology-zh-en.md](LICENSES/chinese-mythology-zh-en.md).
- **Hindu Mythology (EN)**: Dowson, *A Classical Dictionary of Hindu Mythology*, 1879, Mackenzie, 1913, and prints of the Ravi Varma Press (public domain in the United States); see [LICENSES/hindu-mythology-en.md](LICENSES/hindu-mythology-en.md).
- **Hồng Lâu Mộng 紅樓夢 (ZH–VI–EN)**: Chinese Wikisource text (CC BY-SA 4.0) and public-domain pictures; explanations written for YomiLens with AI help; see [LICENSES/hong-lau-mong-zh-vi-en.md](LICENSES/hong-lau-mong-zh-vi-en.md).
- **Truyện Kiều (VI–EN)**: poem and Nôm text from huuquyet/random-tale-of-kieu (MIT), pictures of 1911 (public domain); explanations written for YomiLens with AI help; see [LICENSES/truyen-kieu-vi-en.md](LICENSES/truyen-kieu-vi-en.md).
- **Tam Quốc 三國演義 (ZH–VI–EN)**: Chinese Wikisource text (CC BY-SA 4.0) and public-domain pictures; explanations written for YomiLens with AI help; see [LICENSES/tam-quoc-zh-vi-en.md](LICENSES/tam-quoc-zh-vi-en.md).
- **Tây Du Ký 西遊記 (ZH–VI–EN)**: Chinese Wikisource text (CC BY-SA 4.0) and public-domain pictures; explanations written for YomiLens with AI help; see [LICENSES/tay-du-ky-zh-vi-en.md](LICENSES/tay-du-ky-zh-vi-en.md).
- **Thủy Hử 水滸傳 (ZH–VI–EN)**: Chinese Wikisource text (CC BY-SA 4.0) and public-domain pictures; explanations written for YomiLens with AI help; see [LICENSES/thuy-hu-zh-vi-en.md](LICENSES/thuy-hu-zh-vi-en.md).
- **Liêu Trai 聊齋誌異 (ZH–VI–EN)**: Chinese Wikisource text (CC BY-SA 4.0) and public-domain pictures; explanations written for YomiLens with AI help; see [LICENSES/lieu-trai-zh-vi-en.md](LICENSES/lieu-trai-zh-vi-en.md).
- **Thần Khúc · Divine Comedy (EN–VI)**: public-domain text (Dante, Longfellow 1867) and Doré pictures; explanations written for YomiLens with AI help; see [LICENSES/than-khuc-en-vi.md](LICENSES/than-khuc-en-vi.md).
- **Shakespeare (EN–VI)**: public-domain text and old pictures; explanations written for YomiLens with AI help; see [LICENSES/shakespeare-en-vi.md](LICENSES/shakespeare-en-vi.md).
- **開元占經 (ZH)** is adapted from the [Kanseki Repository](https://www.kanripo.org/) text KR3g0018 (CC BY-SA 4.0); see [LICENSES/kaiyuan-zhanjing-zh.md](LICENSES/kaiyuan-zhanjing-zh.md).
- 18 dictionaries, JMdict and CC-CEDICT among them, have layout and text repairs made for YomiLens; see [LICENSES/layout-changes.md](LICENSES/layout-changes.md).
- Chinese EN/VI/FR source data was prepared from the LingLook dictionary data project.

### Japanese Dictionaries

- **JMdict**, **JMnedict**, and **KANJIDIC** are maintained by the Electronic Dictionary Research and Development Group (EDRDG) and used under the EDRDG license.
- **JMdict in German, Russian, Dutch, Hungarian, Spanish, French, Swedish and Slovenian**, and **KANJIDIC in Spanish and Portuguese**, are linked from [yomidevs/jmdict-yomitan](https://github.com/yomidevs/jmdict-yomitan) and not stored here. The meanings have their own authors and terms; see [LICENSES/jmdict-languages.md](LICENSES/jmdict-languages.md).
- Yomitan-ready JMdict/JMnedict/KANJIDIC packages are from the Yomidevs dictionary build projects and conversion tooling.
- **Jitendex** is based on JMdict/EDRDG data and distributed by the Jitendex project (© Stephen Kraus) under CC BY-SA 4.0. Example sentences are from [Tatoeba](https://tatoeba.org/) (CC BY 2.0 FR).
- **KANJIDIC Vietnamese** is distributed by [KanjiDictVN](https://github.com/trungnt2910/KanjiDictVN). Its generator is MIT-licensed; the package credits KANJIDIC/EDRDG and Vietnamese readings and meanings from [Từ điển Hán Nôm](https://hvdic.thivien.net/).
- **Kanjium Pitch Accents** is generated by toasted-nutbread from Kanjium data and is distributed under CC BY-SA 4.0. The pitch accent notation and other additions were provided by Uros O. through the [Kanjium database](https://github.com/mifunetoshiro/kanjium). The Yomitan package generator is available at [toasted-nutbread/yomichan-pitch-accent-dictionary](https://github.com/toasted-nutbread/yomichan-pitch-accent-dictionary).

### Why JPDB Frequency Is Not Mirrored Here

The upstream JPDB v2.2 package is publicly downloadable, but neither the package repository nor the scraped JPDB dataset currently states a redistribution license. YomiLens therefore does not mirror that ZIP. Users may still import a copy obtained from its upstream source manually with **Import ZIP**.

### English Dictionaries

- **English (WordNet)** uses Open English WordNet (CC BY 4.0) with pronunciation from ipa-dict (MIT); see [LICENSES/english.md](LICENSES/english.md).
- **English Dictionary (EN->EN)** uses MongoDB english-words-definitions (Apache 2.0; the definitions were written by an AI model) with pronunciation from ipa-dict (MIT); see [LICENSES/english.md](LICENSES/english.md).
- **English-Vietnamese Dictionary (EN->VI)** uses data from the Free Vietnamese Dictionary Project by Ho Ngoc Duc (GPL v2); see [LICENSES/en-vi.md](LICENSES/en-vi.md).
- **Từ điển tiếng Việt (Hồ Ngọc Đức)** and **Vietnamese–English Dictionary (Hồ Ngọc Đức)** use data from the Free Vietnamese Dictionary Project (GPL v2 or later); see [LICENSES/vietnamese.md](LICENSES/vietnamese.md).
- **VNEDICT Vietnamese–English** is by [Paul Denisowski](http://www.denisowski.org/Vietnamese/vnedict_readme.htm), licensed under CC BY 3.0; see [LICENSES/vietnamese.md](LICENSES/vietnamese.md).
- **Astronomy (EN)**: *Astronomy* by Andrew Fraknoi, David Morrison and Sidney Wolff, OpenStax, 2016 (CC BY 4.0); see [LICENSES/astronomy-en.md](LICENSES/astronomy-en.md).
- **Physical Geology (EN)**: *Physical Geology*, 2nd Edition, by Steven Earle, BCcampus, 2019 (CC BY 4.0); see [LICENSES/physical-geology-en.md](LICENSES/physical-geology-en.md).
- **Botanical Morphology (EN)**: Asa Gray, *The Elements of Botany*, 1887 (public domain in the United States), digital text from Project Gutenberg; see [LICENSES/botanical-morphology-en.md](LICENSES/botanical-morphology-en.md).
- **Old Astrology (EN)**: Joseph Moxon, 1679 (text from EEBO-TCP, CC0), James Wilson, 1819, and *Alan Leo’s Dictionary of Astrology*, ed. Vivian E. Robson, 1929 (public domain in the United States); see [LICENSES/old-astrology-en.md](LICENSES/old-astrology-en.md).
- **Star Lore (EN)**: R. H. Allen, *Star-Names and Their Meanings*, 1899, and V. E. Robson, *The Fixed Stars and Constellations in Astrology*, 1923 (public domain in the United States); see [LICENSES/star-lore-en.md](LICENSES/star-lore-en.md).
- **Encyclopaedia of Occultism (EN)**: Lewis Spence, 1920 (public domain in the United States); see [LICENSES/encyclopaedia-of-occultism-en.md](LICENSES/encyclopaedia-of-occultism-en.md).
- **Ten Thousand Dreams (EN)**: Gustavus Hindman Miller, *Ten Thousand Dreams Interpreted*, 1901 (public domain in the United States); see [LICENSES/ten-thousand-dreams-en.md](LICENSES/ten-thousand-dreams-en.md).
- **Palmistry (EN)**: Cheiro, *Palmistry for All*, 1916 (public domain in the United States); see [LICENSES/palmistry-cheiro-en.md](LICENSES/palmistry-cheiro-en.md).
- **周易 I Ching (ZH–EN)**: Chinese text from Project Gutenberg, English by James Legge, 1882 (public domain); see [LICENSES/i-ching-zh-en.md](LICENSES/i-ching-zh-en.md).
- **神相全編 Chinese Face & Palm Reading (ZH–EN)**: Ming edition (public domain), scan from the Internet Archive; see [LICENSES/shenxiang-quanbian-zh-en.md](LICENSES/shenxiang-quanbian-zh-en.md).
- **周公解夢 Zhougong Dream Book (ZH)**: adapted from [Chinese Wikisource](https://zh.wikisource.org/wiki/周公解夢) (CC BY-SA 4.0); see [LICENSES/zhougong-dreams-zh.md](LICENSES/zhougong-dreams-zh.md).
- **English–Chinese (Wiktionary)** uses Chinese translations from Wiktionary, and **English–Chinese (WordNet)** uses Chinese Open Wordnet and WordNet 3.0. Both have pinyin from CC-CEDICT; see [LICENSES/english-chinese.md](LICENSES/english-chinese.md).
- **Japanese–Chinese (WordNet)** uses Japanese WordNet, Chinese Open Wordnet, CC-CEDICT and JMdict, and **Japanese–Chinese (Wiktionary)** uses Chinese Wiktionary; see [LICENSES/japanese-chinese.md](LICENSES/japanese-chinese.md).
- **Illustrated Medical Dictionary (EN)** uses definitions from MeSH 2027, courtesy of the U.S. National Library of Medicine, and pictures from Wikimedia Commons. Every picture keeps its own free licence; see [LICENSES/medical-en-illustrated.md](LICENSES/medical-en-illustrated.md).
- **Medical Terms English–Traditional Chinese** uses open data from the National Academy for Educational Research, Taiwan; see [LICENSES/medical-en-zhtw.md](LICENSES/medical-en-zhtw.md).
- **Từ điển y khoa tiếng Việt** uses Vietnamese Wikipedia (CC BY-SA 4.0), Wikidata, MeSH 2027 and Wikimedia Commons; see [LICENSES/medical-vi.md](LICENSES/medical-vi.md).
- **ICD-10-CM 2023 Chinese–English** uses open data from the National Health Insurance Administration, Taiwan; see [LICENSES/icd10-zhtw-en.md](LICENSES/icd10-zhtw-en.md).
- **Taiwan Medicines** uses open data from the Taiwan Food and Drug Administration; see [LICENSES/tfda-medicines.md](LICENSES/tfda-medicines.md).
- **Signs and Symptoms (HPO)**: this product is using the Human Phenotype Ontology (version 2026-12-09), http://www.human-phenotype-ontology.org ; see [LICENSES/hpo-symptoms.md](LICENSES/hpo-symptoms.md).
- **MedlinePlus Health Topics** are courtesy of MedlinePlus from the National Library of Medicine; see [LICENSES/medlineplus-en.md](LICENSES/medlineplus-en.md).
- **3D Anatomy (EN)**: BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International, with definitions from the NCI Thesaurus™ and MeSH; see [LICENSES/anatomy-3d.md](LICENSES/anatomy-3d.md).
- **Gray's Anatomy 1918 (EN)**: Henry Gray, *Anatomy of the Human Body*, 20th edition, 1918 (public domain in the United States), with modern names from the NCI Thesaurus™; see [LICENSES/gray-1918-en.md](LICENSES/gray-1918-en.md).
- **Skin Diseases 1909 (EN)**: Henry W. Stelwagon, *Essentials of Diseases of the Skin*, 7th edition, 1909 (public domain in the United States), digital text from Project Gutenberg; see [LICENSES/skin-1909-en.md](LICENSES/skin-1909-en.md).
- **CDC Infection Pictures (EN)**: pictures and captions from the [CDC Public Health Image Library](https://phil.cdc.gov) (public domain), definitions from Medical Subject Headings (MeSH) 2027, U.S. National Library of Medicine; see [LICENSES/cdc-infection-pictures-en.md](LICENSES/cdc-infection-pictures-en.md).
- **Pathology for Students (EN)**, **Physiology for Students (EN)**, **Histology for Students (EN)**, **Anatomy for Students (EN)**, **Neuroanatomy for Students (EN)**, **Embryology for Students (EN)**, **Microbiology for Students (EN)**, **Clinical Signs for Students (EN)**: explanations written for YomiLens with AI help, old definitions from Dorland 1927, Stedman 1922 and Gould 1916 (public domain in the United States), pictures from Wikimedia Commons, each with its own free licence; see [LICENSES/medical-students-en.md](LICENSES/medical-students-en.md).
- **Medicinal Plants, Illustrated (EN)** and **Cây thuốc có hình (Tiếng Việt)**: plates from *Köhler's Medizinal-Pflanzen*, 1887–1898 (public domain), scans from the [Biodiversity Heritage Library](https://www.biodiversitylibrary.org/bibliography/623), quotes from Culpeper (1653) and 本草綱目 (Kanseki Repository, CC BY-SA 4.0); see [LICENSES/medicinal-plants.md](LICENSES/medicinal-plants.md).
- **Culpeper’s Complete Herbal (EN)**: Nicholas Culpeper, *The Complete Herbal*, 1653 (public domain), text from [Project Gutenberg](https://www.gutenberg.org/ebooks/49513), plates from *Köhler's Medizinal-Pflanzen* (public domain); see [LICENSES/culpeper-herbal-en.md](LICENSES/culpeper-herbal-en.md).
- **King’s American Dispensatory 1898 (EN)**: H. W. Felter and J. U. Lloyd, 1898 (public domain), scans from the Internet Archive ([volume 1](https://archive.org/details/101515929.nlm.nih.gov), [volume 2](https://archive.org/details/kingsamericandis02kinguoft)), plates from *Köhler's Medizinal-Pflanzen* (public domain); see [LICENSES/kings-dispensatory-en.md](LICENSES/kings-dispensatory-en.md).
- **Biomedical Terms (EN, data from NCI)** is based on the NCI Thesaurus™ of the National Cancer Institute (CC BY 4.0); see [LICENSES/ncit-en.md](LICENSES/ncit-en.md).
- **教育部 dictionaries** are by the Ministry of Education, Taiwan (CC BY-ND 3.0 TW), with the wording unchanged; see [LICENSES/moe-taiwan.md](LICENSES/moe-taiwan.md).

### Korean and Other Languages

- **한국어기초사전 (Korean–Vietnamese, Korean–English, Korean–French, Korean–Chinese, Korean–Japanese, Korean–Russian, Korean–Spanish, Korean–Arabic, Korean–Thai, Korean–Indonesian, Korean–Mongolian)** is by the National Institute of Korean Language, licensed under CC BY-SA 2.0 KR; see [LICENSES/krdict.md](LICENSES/krdict.md).
- **표준국어대사전 (Korean explained in Korean)** is by the National Institute of Korean Language, licensed under CC BY-SA 2.0 KR; see [LICENSES/stdict.md](LICENSES/stdict.md).
- **Wiktionary dictionaries** are by Wiktionary contributors, licensed under CC BY-SA 4.0, via Kaikki and wiktionary-to-yomitan; see [LICENSES/wiktionary.md](LICENSES/wiktionary.md).
- **German–English (Ding / BEOLINGUS)** uses the Ding word list by Frank Richter, TU Chemnitz (GPL v2 or later); see [LICENSES/ding-de-en.md](LICENSES/ding-de-en.md).
- **Ancient Greek–English (Liddell & Scott)** uses the Intermediate Greek-English Lexicon (1889) and short definitions from the Perseus Digital Library and Logeion (CC BY-SA 3.0 US), with word forms analysed by Morpheus; see [LICENSES/ancient-greek.md](LICENSES/ancient-greek.md).
- **Latin–English (Lewis & Short)** uses *A Latin Dictionary* (1879) from the Perseus Digital Library (CC BY-SA 4.0) and short definitions from Logeion, with word forms analysed by Morpheus; see [LICENSES/latin.md](LICENSES/latin.md).
- **Hindi–English (Wiktionary)** is built from the English Wiktionary (CC BY-SA 4.0), extracted by kaikki.org and kaikki-to-yomitan; see [LICENSES/hindi-english.md](LICENSES/hindi-english.md).
- **Sanskrit–English (DCS)** uses the *Digital Corpus of Sanskrit* by Oliver Hellwig (CC BY 4.0); see [LICENSES/sanskrit-english.md](LICENSES/sanskrit-english.md).
- **梵漢佛典詞典（MITRA）** uses MITRA-lexicon by Dharmamitra (CC BY-SA 4.0) and the *Digital Corpus of Sanskrit* by Oliver Hellwig (CC BY 4.0); see [LICENSES/sanskrit-chinese.md](LICENSES/sanskrit-chinese.md).
- **Phạn–Việt (Phật điển)** uses MITRA-lexicon by Dharmamitra (CC BY-SA 4.0) and the *Digital Corpus of Sanskrit* by Oliver Hellwig (CC BY 4.0), with Vietnamese meanings translated for YomiLens with AI help; see [LICENSES/sanskrit-vietnamese.md](LICENSES/sanskrit-vietnamese.md).
- **Hindi–Việt (Wiktionary)** is built from the English Wiktionary (CC BY-SA 4.0), with Vietnamese meanings translated for YomiLens with AI help; see [LICENSES/hindi-vietnamese.md](LICENSES/hindi-vietnamese.md).
- **Russian–English (OpenRussian)** uses data from OpenRussian.org (CC BY-SA 4.0); see [LICENSES/openrussian.md](LICENSES/openrussian.md).
- **North Korean and Old Korean (우리말샘)** use the open dictionary of the National Institute of Korean Language (CC BY-SA 2.0 KR); see [LICENSES/opendict.md](LICENSES/opendict.md).
- **Vietnamese–Korean, –Japanese, –Chinese, –Spanish and –Thai, Japanese–Vietnamese, French–Chinese, French–Japanese, English–Korean, Japanese–Korean, Chinese–Korean and Chinese–Japanese** are built from the translations in the 한국어기초사전 of the National Institute of Korean Language (CC BY-SA 2.0 KR), with CVDICT and CFDICT for the Chinese ones and 우리말샘 for English–Korean; see [LICENSES/nikl-pairs.md](LICENSES/nikl-pairs.md).
- **English–Chinese (ECDICT)**, Simplified and Traditional, uses ECDICT by Linwei (skywind3000) and contributors (MIT); see [LICENSES/ecdict.md](LICENSES/ecdict.md).
- **English–Japanese (EJDict)** uses ejdict-hand by kujirahand and contributors (public domain, CC0); see [LICENSES/ejdict.md](LICENSES/ejdict.md).
- **English–Spanish (WikDict)** uses WikDict by Karl Bartel, from Wiktionary via DBnary (CC BY-SA 4.0); see [LICENSES/wikdict-en-es.md](LICENSES/wikdict-en-es.md).
- **Persian–English (Steingass 1892)** uses F. Steingass, *A Comprehensive Persian-English Dictionary* (public domain), with text prepared by T. S. Beers (MIT); see [LICENSES/persian.md](LICENSES/persian.md).

### Tarot

- **Tarot (Vietnamese, English)** uses public-domain pictures and books (Rider-Waite-Smith 1909, Marseille, Sola Busca; A. E. Waite, Book T, Papus) and the MIT-licensed Tarotoo dataset; see [LICENSES/tarot.md](LICENSES/tarot.md).

### Yomitan

YomiLens uses dictionary formats, language logic, and ideas inspired by the Yomitan ecosystem.

Special thanks to the [Yomitan project](https://github.com/yomidevs/yomitan) and the [Yomitan contributors](https://github.com/yomidevs/yomitan?tab=readme-ov-file#contributing) for building and maintaining the modern popup dictionary tooling that made this workflow possible.

## Support

If these dictionaries or YomiLens help your study workflow, you can support the project here:

[ko-fi.com/marshnguyen](https://ko-fi.com/marshnguyen)

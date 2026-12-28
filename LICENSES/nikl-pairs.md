# Vietnamese–Korean, Vietnamese–Japanese, Japanese–Vietnamese, Vietnamese–Chinese, Vietnamese–Spanish, Vietnamese–Thai, French–Chinese, French–Japanese, English–Korean, Japanese–Korean, Chinese–Korean, Chinese–Japanese

Files: `vietnamese-korean.zip`, `vietnamese-japanese.zip`, `japanese-vietnamese.zip`, `vietnamese-chinese.zip`, `vietnamese-spanish.zip`, `vietnamese-thai.zip`, `french-chinese.zip`, `french-japanese.zip`, `english-korean.zip`, `japanese-korean.zip`, `chinese-korean.zip`, `chinese-japanese.zip` (in this repository)

Sources:

- All of them: 한국어기초사전, 국립국어원 (National Institute of Korean Language, NIKL), https://krdict.korean.go.kr/ , data of 2026-06-19 from [spellcheck-ko/korean-dict-nikl](https://github.com/spellcheck-ko/korean-dict-nikl). [CC BY-SA 2.0 KR](https://creativecommons.org/licenses/by-sa/2.0/kr/).
- `english-korean.zip`: also the terms that 우리말샘 (NIKL, https://opendict.korean.go.kr/ , same GitHub copy) gives with an English equivalent. CC BY-SA 2.0 KR. Dialect, North Korean and old words were left out, and long explanations were cut to their first sentence.
- `chinese-korean.zip`, `chinese-japanese.zip`: pinyin and Traditional characters from CC-CEDICT, through CVDICT. CC BY-SA 4.0.
- `vietnamese-chinese.zip`: also [CVDICT](https://github.com/ph0ngp/CVDICT) by Phong Phan, translated from [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cc-cedict), largely with an AI model. CC BY-SA 4.0.
- `french-chinese.zip`: also [CFDICT](https://chine.in/mandarin/dictionnaire/CFDICT/), Chine Informations. CC BY-SA 3.0. Its Traditional characters and some pinyin come from CC-CEDICT, through CVDICT.

These files are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Changes (2026-12-27): these are not dictionaries that NIKL published. NIKL translated each meaning of its Korean dictionary into several languages; here two of those languages are joined on the same Korean meaning, and the words are sorted by the first one. Some headwords are therefore long phrases or unusual senses. Words listed under "CVDICT" or "CFDICT" come from reading those Chinese dictionaries backwards. NIKL gives Chinese in Simplified characters; Traditional forms were added automatically with [OpenCC](https://github.com/BYVoid/OpenCC) and CC-CEDICT, and pinyin from CC-CEDICT. Examples, audio and pictures were left out.

Changes (2026-12-28): the four dictionaries to Korean and Japanese from English, Japanese and Chinese were added, made the same way. In `japanese-vietnamese.zip`, adjectives that ended in だ are now listed without it, so that a lookup finds them.

The build scripts are inside each file under `source/`.

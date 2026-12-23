# Match Sans

Match Sans is the typeface of our corporate design. It is derived from
[Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans) and, like
Noto Sans, is free for everyone to use under the
[SIL Open Font License 1.1](MatchSans/OFL.txt).

## Fonts

Ready-to-install TTF files are in [MatchSans/](MatchSans/):

| Family           | Styles                             |
| ---------------- | ---------------------------------- |
| Match Sans       | Regular, Bold, Italic, Bold Italic |
| Match Sans Light | Regular, Bold, Italic, Bold Italic |

Each family is style-linked, so the Bold and Italic buttons in office
applications work as expected.

## Building

The fonts are static instances of the Noto Sans variable fonts with fixed
weight and width and, for some styles, built-in letter spacing. The exact
values are in the `FAMILIES` table in [build_font.py](build_font.py).

1. Install [fontTools](https://github.com/fonttools/fonttools): `pip install fonttools`
2. Download Noto Sans from Google Fonts and unpack it. The folder must contain
   `NotoSans-VariableFont_wdth,wght.ttf` and
   `NotoSans-Italic-VariableFont_wdth,wght.ttf`.
3. Run the script and point it at that folder:

   ```
   python build_font.py --src path/to/Noto_Sans
   ```

   Without `--src`, the script uses the `NOTO_SANS_DIR` environment variable,
   or a `Noto_Sans` folder next to the script.

## License

- **Fonts:** [SIL Open Font License 1.1](MatchSans/OFL.txt). You may use,
  embed, modify and redistribute them freely, including commercially. They may
  not be sold on their own, and modified versions must stay under the same
  license. Original design: Copyright 2022 The Noto Project Authors.
- **Build script:** MIT, see [LICENSE](LICENSE).

Noto is a trademark of Google LLC. Match Sans is not affiliated with or
endorsed by Google or the Noto project.

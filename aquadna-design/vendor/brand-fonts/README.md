# Brand fonts (not in this repository)

Jacobs Chronos is proprietary: © Jacobs, licensed under the Dalton Maag EULA.
This repository is public, so the font files are **never committed**. Git
ignores every file in this folder except this README.

## To see the brand typeface locally

Do one of these:

1. Install Jacobs Chronos on your computer from the licensed source. `assets/brand.css` finds it with `local()`.
2. Or copy the licensed files into this folder with these names:

| File | Face |
| --- | --- |
| `JacobsChronos_Bd.ttf` | Jacobs Chronos Bold |
| `JacobsChronos_BdIt.ttf` | Jacobs Chronos Bold Italic |
| `JacobsChronos_CdBd.ttf` | Jacobs Chronos Cd Bold |
| `JacobsChronos_CdBdIt.ttf` | Jacobs Chronos Cd Bold Italic |
| `JacobsChronos_CdIt.ttf` | Jacobs Chronos Cd Italic |

Without the fonts, brand pages show IBM Plex Sans. This is expected, and every brand layout must work with it (AQ-BRD-03).

## Never

- Commit the files, or remove them from `.gitignore`.
- Convert them to a `data:` URI, or put them on a web server, a CDN, or a published artifact.
- Use the brand typeface in working UI or for data (AQ-BRD-01).

`scripts/lint.py` reports a Chronos font file that git does not ignore, and a Chronos `@font-face` that loads from `data:` or `http(s):` (AQ-BRD-02).

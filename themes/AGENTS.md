---
name: blt-theme
description: Build or change a color theme for blt (bloodletter), the terminal Markdown reader. Use when someone asks for a blt theme, wants different colors in blt, or edits a .toml file in a blt themes folder.
---

# Building a theme for blt

A theme is one `.toml` file with named colors. The file name is the theme's name: `moss.toml` is `moss`.
Themes go in `~/.config/bloodletter/themes/`, or in `$XDG_CONFIG_HOME/bloodletter/themes/` if that is set.

## Steps

1. Run `blt --new-theme NAME`. It creates `NAME.toml` with every color filled in, and prints the path. It
   never replaces a file. Names can have letters, digits, `-` and `_`.
2. Change the colors in that file.
3. Run `blt --check-theme NAME`, and fix what it reports. An error means blt can't use the file. A warning
   means some text is hard to read.
4. Ask the person to open any Markdown file with `blt`, press `T`, and choose the theme. While it is
   chosen, blt shows changes as soon as the file is saved, so you can adjust it together.

You can't see the result yourself, so ask what looks wrong instead of guessing.

## The file

```toml
# moss: dark green
background = "#0f1410"
text = "#dfe8dc"
accent = "#8fc77a"
```

- One `name = "#rrggbb"` on each line. Always six digits.
- `#` starts a comment.
- There are no sections, and no other settings.
- Only `background` and `text` are required. A color that is left out uses the one in the last column below.

## The colors

| Name | What it colors | If left out |
|---|---|---|
| `background` | Everything behind the text | required |
| `text` | Normal text | required |
| `muted` | Quiet text: status bar, image descriptions, lines under headings | `text` |
| `link` | Links. A chosen link is filled with this color | `accent` |
| `heading1_text` | The largest heading | `selection_text` |
| `heading1_background` | The block behind the largest heading | `selection_background` |
| `heading2` | Second level headings | `accent` |
| `heading3` | Third level headings and table headers | `heading2` |
| `heading4` | Smaller headings, and folders in the file tree | `heading3` |
| `accent` | List markers, quote bars, borders of what has the keyboard, the scrollbar's handle | `text` |
| `line` | The line above the status bar, and borders at rest | `muted` |
| `scrollbar` | The scrollbar's track | `line` |
| `notice` | Messages and match counts in the status bar | `accent` |
| `selection_text` | The chosen row in the sidebars and lists | `background` |
| `selection_background` | The fill of that row | `accent` |
| `match_text` | Text on search matches | `background` |
| `match_background` | Search matches | `accent` |
| `current_match_background` | The match you are at | `notice` |
| `code_text` | Code | `text` |
| `code_background` | The panel behind code | `background` |
| `inline_code` | `code` inside a sentence, on `code_background` | `accent` |
| `keyword` | Keywords and operators in code | `accent` |
| `string` | Strings | `code_text` |
| `comment` | Comments | `muted` |
| `number` | Numbers and constants | `notice` |
| `type` | Types | `heading4` |
| `function` | Functions and properties | `link` |
| `added` | Added lines in a diff | `string` |
| `removed` | Removed lines in a diff | `accent` |

## Making it look good

- Choose `background` and `text` first, then one `accent`. Take the rest from a small family of colors.
  Five or six different hues are plenty.
- Keep `code_background` close to `background`: a little lighter in a dark theme, a little darker in a
  light one.
- `line` and `scrollbar` should almost disappear. `muted` should be quieter than `text` but easy to read.
- `current_match_background` has to stand out from `match_background`.
- A light theme is not a dark one turned around. Text colors need to be much darker, or they fade on a
  light background.
- To copy a known theme, use its published colors, and say in a comment at the top where they are from.

## Adding a theme to blt itself

In blt's source code, put the file in `themes/`, run `sh tools/bundle-themes.sh`, and run the tests. They
check that every theme that ships has no errors and no warnings.

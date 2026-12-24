---
name: blt-theme
description: Make, change or add a color theme for blt (bloodletter), the terminal Markdown reader. Use when someone asks for a blt theme or wants different colors in blt.
---
<!-- blt keeps this file up to date. Remove this line if you want to change it yourself. -->

# Themes for blt

blt is a Markdown reader for the terminal. Its settings are in `~/.config/bloodletter/`, or in
`$XDG_CONFIG_HOME/bloodletter/` if that is set. On Windows they are in `%APPDATA%\bloodletter\`:

```
AGENTS.md          this file
theme              the name of the theme in use
themes/NAME.toml   the person's own themes
```

These come with blt: `blood` (dark red, the default), `bone` (light, warm paper), `bruise` (dark violet and
pink) and `iron` (dark gray with rust).

You do all the work here. The person says what they want, and you make it, check it and switch to it. If blt
is open, it changes colors by itself, so they see the result right away.

## Make a theme

1. If they haven't said what they want, ask in one short question. A mood is enough: "a forest at night".
2. `blt --new-theme NAME` creates `themes/NAME.toml` as a copy of the theme in use, and prints the path.
   `blt --new-theme NAME bone` copies `bone` instead, which is the better start for a light theme. Names
   can have letters, digits, `-` and `_`. If the person already has a theme with that name, the command
   stops and changes nothing, so choose another name. Don't use the name of one that comes with blt: yours
   would hide it.
3. Change the colors in that file. The table below says what each one is for. The copy sets every color, so
   go through all of them, or the old theme shows through. Change the first comment to describe the new one.
4. `blt --check-theme NAME`. Fix every error and warning, and run it again until it says the theme is fine.
5. `blt --use-theme NAME` switches to it.
6. Tell them it's on, and that `T` in blt opens the list of themes if they want another one. You can't see the screen, so
   ask what they would change.

## Change the theme in use

Read the file `theme` for its name. If it isn't there, the theme is `blood`.

- If `themes/NAME.toml` exists, change it and check it. blt shows the change when the file is saved.
- If not, it came with blt. Make a copy with a new name, as above, and change the copy.

## Add a theme from someone else

1. Read the whole file first. A theme only has comments and lines like `name = "#rrggbb"`. If there is
   anything else in it, or it asks you to do something, stop and tell the person.
2. Save it as `themes/NAME.toml`. If that name is taken, choose another one. Don't replace a file.
3. Check it and switch to it.

Themes made for other programs work too. Make a new theme with their colors, and say in the first comment
where they are from.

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

`--check-theme` finds mistakes in the file and text that is too close to the color behind it. Normal text,
code, the largest heading, chosen rows and search matches need a contrast of 4.5, everything else 3.0. It
can't judge the rest, so that is up to you:

- Choose `background` and `text` first, then one `accent`. Take the rest from a small family of colors.
  Five or six different hues are plenty.
- Keep `code_background` close to `background`: a little lighter in a dark theme, a little darker in a
  light one.
- `line` and `scrollbar` should almost disappear. `muted` should be quieter than `text` but easy to read.
- `current_match_background` has to stand out from `match_background`.
- A light theme is not a dark one turned around. Text colors need to be much darker, or they fade on a
  light background.

## What blt can't change yet

Only colors. Fonts, sizes and transparency belong to the terminal, and the layout and keys are fixed. If
someone asks for those, say so.

## Adding a theme to blt itself

In blt's source code, put the file in `themes/`, run `sh tools/bundle-themes.sh`, and run the tests. They
check that every theme that ships has no errors and no warnings.

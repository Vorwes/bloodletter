# bloodletter

A Markdown reader for the terminal. The command is `blt`.

![blt showing a Markdown file, with the file tree on the left](docs/blt.png)

- Headings, lists, tables, callouts and highlighted code, wrapped to your window
- A file tree, a table of contents, and search
- Links between Markdown files open inside blt, and `backspace` goes back
- The page updates when the file changes
- Four color themes, and your coding agent can make you more

It is written in [Blood](https://blood-lang.org) with [batatui](https://github.com/orhun/batatui).

## Install

You need [Blood](https://github.com/anomalyco/blood) to build it.

```sh
git clone https://github.com/Vorwes/bloodletter.git
cd bloodletter
blood build -o blt
mkdir -p ~/.local/bin && cp blt ~/.local/bin/
```

If your shell can't find `blt` after that, add `~/.local/bin` to your `PATH`.

So far it has only been tried on Linux.

## Use

```sh
blt README.md    # read a file
blt              # pick a file from this folder
blt notes/       # pick a file from another folder
```

Press `?` for the keys and `q` to quit. When the output is a pipe, blt prints the page as plain text.

## Keys

| Key | Action |
|---|---|
| `j` `k`, arrows, mouse wheel | Scroll |
| `space` `b`, `PgDn` `PgUp` | Scroll a page |
| `d` `u` | Scroll half a page |
| `g` `G` | Go to the start or the end |
| `[` `]` | Previous or next heading |
| `t` | Show or hide the table of contents. Click a heading to go to it |
| `tab` | Move between the page and the sidebar |
| `o` | Outline: pick a heading with `j` `k` and Enter |
| `l` `L` | Next or previous link |
| Enter or click | Open the link |
| `backspace` | Go back |
| `e` | Show or hide the files |
| `/` then `n` `N` | Search, then next or previous match |
| `esc` | Clear the search |
| `T` | Choose a color theme |
| `?` | Help |
| `q` | Quit |

In the table of contents, `j` and `k` move through the headings and the page follows. Enter or `tab`
keeps the new place, and `esc` goes back to where you were.

## Files

`e` opens a tree of folders and Markdown files on the left. It stays open while you read.

| Key | Action |
|---|---|
| `j` `k`, arrows | Move through the tree |
| Enter, `l` or click | Open a file, or fold and unfold a folder |
| `h` | Fold the folder, or go out of it |
| `-`, or click the top row | Show the folder above |
| `/` | Find a file by name in this folder and the ones inside it |
| `esc` or `tab` | Go to the page. `tab` comes back |
| `e` | Close the tree |

Only folders with Markdown files somewhere inside are shown. Hidden files are left out, and `/` skips
`node_modules`.

## Themes

![The four themes: blood, bone, bruise and iron](docs/themes.png)

Press `T` to choose a theme. The page shows each one as you move. `blood`, `bone`, `bruise` and `iron` come
with blt.

To get your own, tell your coding agent what you want:

```
Read ~/.config/bloodletter/AGENTS.md, then make me a theme: dark green, like a forest
```

It makes the theme and switches to it, and an open blt changes colors in front of you. Keep talking to it
until you like the result. To add a theme someone shared, give your agent the link. `y` in the theme list
copies the first part of that line.

blt puts the `AGENTS.md` there the first time you open it. A theme is a small file with named colors, so you
can also make one by hand: the [same instructions](themes/AGENTS.md) explain every color and the commands
`--new-theme`, `--check-theme` and `--use-theme`.

## Links and changes

Links to other Markdown files and to sections (`guide.md`, `#keys`, `guide.md#keys`) open inside blt.

When the file changes, blt shows the new version, keeps your place and says `Updated` for a moment.

## Limits

- The table of contents needs a window at least 64 columns wide. In narrower ones,
  `t` and `tab` open the outline, and the files take the whole window.
- Images show as their description. Footnotes and math show as plain text.
- Web links open with your terminal's own link support, if it has any. Links to other kinds of local
  files don't open.
- It can't read from a pipe yet, because standard input is the keyboard.
- Search ignores case for A to Z only.

## Development

```sh
blood test bloodletter_tests.blood
blood check main.blood bloodletter_tests.blood
```

Name the files when you run `blood check`. On its own it also checks batatui's demo program, which
asks for more access than `package.blood` gives it, and fails. Here batatui only draws. It can't use
your terminal, files or network by itself.

After changing `package.blood`, run `blood pkg lock`. After changing the `themes` folder, run
`sh tools/bundle-themes.sh`.

## License

[MIT](LICENSE)

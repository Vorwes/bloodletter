# bloodletter

A Markdown reader for the terminal, written in [Blood](https://blood-lang.org) with
[batatui](https://github.com/orhun/batatui).

```sh
blood build -o blt
./blt README.md    # read a file
./blt              # pick a file from this folder
```

It shows headings, lists, task lists, quotes, callouts, tables, links and highlighted code, wrapped
to your window. When the output is a pipe, it prints the page as plain text instead.

## Keys

| Key | Action |
|---|---|
| `j` `k`, arrows, mouse wheel | Scroll |
| `space` `b`, `PgDn` `PgUp` | Scroll a page |
| `d` `u` | Scroll half a page |
| `g` `G` | Go to the start or the end |
| `[` `]` | Previous or next heading |
| `t` | Show or hide the table of contents. Click a heading to go to it |
| `tab` | Move between the page and the table of contents |
| `o` | Outline: pick a heading with `j` `k` and Enter |
| `l` `L` | Next or previous link |
| Enter or click | Open the link |
| `backspace` | Go back |
| `e` | Browse files |
| `/` then `n` `N` | Search, then next or previous match |
| `esc` | Clear the search |
| `?` | Help |
| `q` | Quit |

In the table of contents, `j` and `k` move through the headings and the page follows. Enter or `tab`
keeps the new place, and `esc` goes back to where you were.

The file explorer lists folders and Markdown files. Enter or a click opens one, `h` goes up a folder, and
`esc` goes back to the page. Hidden files are left out.

Links to other Markdown files and to sections (`guide.md`, `#keys`, `guide.md#keys`) open inside blt.

When the file changes, blt shows the new version, keeps your place and says `Updated` for a moment.

## Working on it

```sh
blood test bloodletter_tests.blood
blood check main.blood bloodletter_tests.blood
```

Name the files when you run `blood check`. On its own it also checks batatui's demo program, which
asks for more access than `package.blood` gives it, and fails. Here batatui only draws. It can't use
your terminal, files or network by itself.

After changing `package.blood`, run `blood pkg lock`.

## Limits

- The table of contents needs a window at least 64 columns wide. In narrower ones,
  `t` and `tab` open the outline.
- Images show as their description. Footnotes and math show as plain text.
- Web links open with your terminal's own link support, if it has any. Links to other kinds of local
  files don't open.
- It can't read from a pipe yet, because standard input is the keyboard.
- Search ignores case for A to Z only.

# bloodletter

A Markdown reader for the terminal, written in [Blood](https://blood-lang.org) with
[batatui](https://github.com/orhun/batatui).

```sh
blood build -o blt
./blt README.md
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
| `o` or `tab` | Outline: pick a heading with `j` `k` and Enter |
| `/` then `n` `N` | Search, then next or previous match |
| `esc` | Clear the search |
| `?` | Help |
| `q` | Quit |

## Working on it

```sh
blood test bloodletter_tests.blood
blood check main.blood bloodletter_tests.blood
```

Name the files when you run `blood check`. On its own it also checks batatui's demo program, which
asks for more access than `package.blood` gives it, and fails. Here batatui can use the terminal and
the clock, but not your files or the network.

After changing `package.blood`, run `blood pkg lock`.

## Limits

- The table of contents needs a window at least 64 columns wide. In narrower ones, `t` opens the outline.
- Images show as their description. Footnotes and math show as plain text.
- Links open with your terminal's own link support, if it has any. Links to local files don't open.
- It can't read from a pipe yet, because standard input is the keyboard.
- Search ignores case for A to Z only.

<div align="center">

<p>
  <img src="docs/logo.svg" alt="The bloodletter logo: a # dripping blood" width="132">
</p>

# bloodletter

A Markdown reader for the terminal.

<p>
  <a href="https://github.com/Vorwes/bloodletter/releases/latest"><img src="https://img.shields.io/github/v/release/Vorwes/bloodletter?label=release&amp;labelColor=4d2733&amp;color=a01230" alt="Latest release"></a>
  <a href="https://blood-lang.org"><img src="https://img.shields.io/badge/written_in-Blood-a01230?labelColor=4d2733" alt="Written in Blood"></a>
  <a href="#install"><img src="https://img.shields.io/badge/runs_on-Linux_%7C_macOS_%7C_Windows-a01230?labelColor=4d2733" alt="Runs on Linux, macOS and Windows"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Vorwes/bloodletter?labelColor=4d2733&amp;color=a01230" alt="MIT license"></a>
</p>

</div>

![blt opening a file, showing its contents, searching all files and changing the theme](docs/demo.gif)

- Headings, lists, tables, callouts, footnotes and highlighted code, wrapped to your window
- Headings, links, lists and tables written in HTML, as at the top of many READMEs
- Formulas (`$x^2$`, `$$` and `math` blocks) drawn as text, with fractions, roots and matrices
- Pictures, drawn with colored blocks in any terminal with full colors
- Mermaid diagrams, drawn with lines and boxes: flowcharts, sequences, states, classes, entities, requirements, plans
  (Gantt), mind maps, timelines, journeys, commit graphs, boards, quadrants, flows (Sankey), systems (C4 and
  architecture), blocks, packets, treemaps, radars, pie, bar and line charts
- Sections and `<details>` that fold
- A file tree, a table of contents, and search through one file or all of them
- Tasks to check off with Enter or a click
- Changes from Git, one version below the other or side by side
- Tabs, to keep more than one page open
- Links between Markdown files and to footnotes open inside blt, and `backspace` goes back
- `i` lets you write in the page itself, and `E` opens the file in your editor
- The page updates when the file changes
- Opens a file where you left it, and keeps bookmarks
- Reads from a pipe or the web, and copies code blocks
- Four color themes, another one for light terminals if you like, and your coding agent can make you more

It is written in [Blood](https://blood-lang.org) with [batatui](https://github.com/orhun/batatui).

## Install

Download the file for your system from [Releases](https://github.com/Vorwes/bloodletter/releases/latest), and
put `blt` in a folder that is on your `PATH`.

| System | File |
|---|---|
| Linux | `blt-linux-x86_64.tar.gz` or `blt-linux-arm64.tar.gz` |
| macOS 15 or newer, Apple silicon | `blt-macos-arm64.tar.gz` |
| Windows 10 or 11 | `blt-windows-x86_64.zip` |

On Linux and macOS, this does it. Change the file name for your system:

```sh
curl -fsSL https://github.com/Vorwes/bloodletter/releases/latest/download/blt-linux-x86_64.tar.gz | tar xz
mkdir -p ~/.local/bin && mv blt-*/blt ~/.local/bin/
```

The programs aren't signed. If you download with a browser, macOS blocks `blt` until you run
`xattr -d com.apple.quarantine blt`, and Windows may ask before the first start. On Windows, use
[Windows Terminal](https://aka.ms/terminal).

### Update

```sh
blt update
```

This downloads the latest release, checks it and replaces `blt`. It uses `curl` and `tar`, which come with
Windows, macOS and most Linux systems. On Windows the old version stays beside the new one as `blt.exe.old`
until the next update. To read a file or folder called `update`, write `blt ./update`.

### Complete with Tab

Your shell can complete the options and the names of themes. Add the line for your shell to its settings:

| Shell | File | Line |
|---|---|---|
| bash | `~/.bashrc` | `eval "$(blt --completions bash)"` |
| zsh | `~/.zshrc`, after `compinit` | `eval "$(blt --completions zsh)"` |
| fish | `~/.config/fish/config.fish` | `blt --completions fish \| source` |

### Build it yourself

You need [Blood](https://github.com/anomalyco/blood).

```sh
git clone https://github.com/Vorwes/bloodletter.git
cd bloodletter
blood build -o target/release/blt
```

## Use

```sh
blt README.md    # read a file
blt              # pick a file from this folder
blt notes/       # pick a file from another folder
blt a.md b.md    # open files in tabs

git show v1.0:README.md | blt    # read what another program prints

blt --diff                       # see what you changed in a project
blt --diff --staged              # or anything else that git diff can show
git show | blt                   # the same for a commit

blt github.com/anomalyco/blood   # read the README of a project
blt https://example.com/page.md  # read a page from the web

blt --width 120 README.md        # use more of a wide window
blt --print README.md            # print the page with colors instead of opening it
blt --color README.md | less -R  # the same into another program
```

Files with code open too, with colors: `blt src/main.rs`.

Press `?` for the keys and `q` to quit. When the output is a pipe, blt prints the page as plain text.

## Keys

| Key | Action |
|---|---|
| `j` `k`, arrows, mouse wheel | Scroll |
| `space` `b`, `PgDn` `PgUp` | Scroll a page |
| `d` `u` | Scroll half a page |
| `g` `G` | Go to the start or the end |
| `:` | Go to a line of the file, or to a part of the page such as `50%` |
| `[` `]` | Previous or next heading |
| `z` | Close or open the section you are in |
| `Z` | Close all sections, or open them |
| `t` | Show or hide the table of contents. Click a heading to go to it |
| `tab` | Move between the page and the sidebar |
| `o` | Outline: pick a heading with `j` `k` and Enter |
| `l` `L` | Next or previous link |
| Enter or click | Open the link, or check the box of a task. Web links open in your browser |
| `c` | Copy the address of the chosen link |
| `backspace` or `B`, `F` | Go back, or forward again |
| `O`, or the middle mouse button | Open the chosen link in a new tab. Without a link, `O` opens this page again |
| `<` `>`, `1` to `9` | Previous or next tab, or the one with this number |
| `x` | Close the tab |
| `e` | Show or hide the files |
| `i` | Write in the page: see [Editing](#editing) |
| `E` | Edit the file in your editor |
| `m` | Set a bookmark where you are, or remove it |
| `r` | List your bookmarks and recent files |
| `/` then `n` `N` | Search, then next or previous match |
| `s` | Search the text of all files |
| `esc` | Clear the search |
| `y` | Copy the first code block on screen. Press it again for the next one |
| `#` | Number the lines of code, or stop |
| `w` | Keep long lines of code whole, or wrap them |
| `←` `→` | Move code that doesn't wrap, and diagrams wider than the page |
| `v` | Show the two versions of a change side by side, or below each other |
| `T` | Choose a color theme |
| `,` | Change the settings in your editor |
| `?` | Help |
| `q` | Quit |

`O` opens the chosen file in a new tab from the files and the bookmarks too, and `ctrl-t` does it everywhere, also
while you search. Each tab has its own way back, search and place on the page. A click on the row of tabs changes tabs,
and the middle button closes one.

In the table of contents, `j` and `k` move through the headings and the page follows. Enter or `tab`
keeps the new place, and `esc` goes back to where you were.

## Searching all files

`s` searches the text of every Markdown file in the folder you're in and the ones inside it. Results show
up while you type. Move with the arrows, and press Enter or click to open the file at that line, with every
match marked. `s` again brings the list back.

It finds the text as you read it, so `very important` also finds `very **important**`, or the two words on
separate lines. Hidden files, `node_modules` and files over 16 MB are skipped.

## Bookmarks and recent files

`blt FILE` opens a file where you left it, and `g` goes to its start. `r` lists your bookmarks and the last 100 files you
read. Move with `j` `k`, open one with Enter, and remove one with `d`.

They are in `~/.config/bloodletter/places` on your computer, or in the same folder as your own themes on other systems.
Delete that file to forget all of them.

## Editing

`i` shows the source of the page where you're reading, and you can write in it. Nothing is in the file until you save.

| Key | Action |
|---|---|
| `ctrl-s` | Save |
| `esc` | Go back to the page. Asks first if something isn't saved |
| `ctrl-z` `ctrl-y` | Undo, or do it again |
| `ctrl-k` `ctrl-u` | Cut the line, or put back what was cut. Several `ctrl-k` in a row cut several lines |
| `ctrl-←` `ctrl-→`, `ctrl-w` | Move by a word, or remove the one before. `alt-b`, `alt-f` and `alt-backspace` do too |
| `home` `end`, `ctrl-home` `ctrl-end` | Go to the start or end of the line, or of the text |

Enter goes on with a list or a quote, and once more ends it. If another program changed the file in the meantime, blt
says so before it writes over it. If blt has to stop, the text you didn't save is in `~/.config/bloodletter`, as
`unsaved-` and the name of the file.

`E` opens the file in your editor, at the line you're reading. Close the editor to come back to the
updated page. In the file explorer, `E` edits the chosen file.

`blt` uses the editor in `VISUAL` or `EDITOR`, such as `nvim` or `code --wait`. If neither is set, it
uses one that comes with your system. Vim, Neovim, Emacs, nano, micro, Helix, Kakoune, VS Code, Zed,
Sublime Text and a few others open at the right line, and any other editor opens the file.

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

On Windows the file is `%APPDATA%\bloodletter\AGENTS.md`.

It makes the theme and switches to it, and an open blt changes colors in front of you. Keep talking to it
until you like the result. To add a theme someone shared, give your agent the link. `y` in the theme list
copies the first part of that line.

blt puts the `AGENTS.md` there the first time you open it. A theme is a small file with named colors, so you
can also make one by hand: the [same instructions](themes/AGENTS.md) explain every color and the commands
`--new-theme`, `--check-theme` and `--use-theme`.

## Settings

Press `,` to open the settings in your editor. Save, and blt uses them at once. They are in `settings.toml`, in the same
folder as your bookmarks:

| Setting | Usual value | What it does |
|---|---|---|
| `width` | `100` | The widest a page gets, in columns. `--width` counts more |
| `contents` | `false` | Shows the table of contents when blt starts |
| `line_numbers` | `false` | Numbers the lines of code |
| `wrap_code` | `true` | Wraps long lines of code. Without it, `←` and `→` move them |
| `mouse` | `true` | Scrolls and clicks. Without it, your terminal selects text as it always does |
| `pictures` | `true` | Draws pictures. Without it, only their description shows |
| `remember` | `true` | Opens files where you left them, and lists recent files |
| `light_theme` | none | The theme to use while your terminal has a light background, such as `"bone"` |

## Changes from Git

`blt --diff` shows what `git diff` does, and passes on everything after it: `blt --diff --staged`,
`blt --diff main..next`, `blt --diff -- docs`. Each file is a section, so `t` lists the files, `]` goes to the next one
and `z` closes it. `v` puts the two versions next to each other in a wide window, `l` and Enter open the file, and `E`
edits it at that line. Patches and the output of `git show` and `git log -p` look the same: `git log -p | blt`,
`blt fix.patch`.

## Links and changes

Links to other Markdown files, to code and to sections (`guide.md`, `main.rs`, `#keys`, `guide.md#keys`) open inside blt. So do
wiki links as in Obsidian: `[[guide]]`, `[[guide#Keys]]` and `[[guide|the guide]]`, from the folder of the file.

A link to a folder opens it in the list of files.

To check off a task such as `- [ ] Buy milk`, choose its box with `l` and press Enter, or click it. The same again
clears it. blt writes just that one letter. Besides that, it only changes a file when you save in it: see
[Editing](#editing).

Footnotes are at the end of the page. Choose a number with `l` to see its note in the status bar, and press
Enter to go there.

A `<details>` starts closed, as on GitHub. Choose its title with `l` and press Enter, or click it. Searching and
links open the parts they lead to.

In a page from the web, links to other pages there open too. blt gets them with `curl`, and only when you open one.

When the file changes, blt shows the new version, keeps your place and says `Updated` for a moment.

## Limits

- The table of contents needs a window at least 64 columns wide. In narrower ones,
  `t` and `tab` open the outline, and the files take the whole window.
- Mermaid diagrams that blt can't read show as their source, and so do ones wider than the page when you print it.
  Radars are drawn as bars, treemaps as a tree, and the lines between blocks are listed below them.
- Pictures are drawn with colored blocks, so small details get lost. Ones from the web show as their description, and so do
  icons, badges and SVG files with text in them.
- Links to pictures and other files that aren't text don't open, and neither do links to folders in a page from the web. When you read on another computer, as with SSH, there is no
  browser for web links. Your terminal may open them itself, often with `ctrl` and a click.
- Copying needs a terminal that lets programs use the clipboard. Most do, but macOS Terminal doesn't.
  tmux needs `set -g set-clipboard on`.
- Searching all files reads them, so OneDrive downloads the Markdown files it only keeps online.
- Text from a pipe shows once all of it has arrived.

## Development

```sh
blood test src/tests/bloodletter_tests.blood
blood check src/main.blood src/tests/bloodletter_tests.blood
blood build --dev -o target/debug/blt    # builds faster, runs slower
```

Name the files when you run `blood check`. On its own it also checks batatui's demo program, which
asks for more access than `package.blood` gives it, and fails. Here batatui only draws. It can't use
your terminal, files or network by itself.

To release a version, change it in `package.blood` and `src/main.blood`, then push a tag such as `v0.1.0`.
GitHub builds and tests every system and makes a draft release.

After changing `package.blood`, run `blood pkg lock`. After changing the `themes` folder, run
`sh tools/bundle-themes.sh`.

## License

[MIT](LICENSE)

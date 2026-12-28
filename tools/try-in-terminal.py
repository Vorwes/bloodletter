"""Uses blt in a real terminal, to check a build: python3 tools/try-in-terminal.py path/to/blt

For Linux and macOS. The settings go in a temporary folder.
"""
import fcntl, functools, http.server, os, pty, re, select, signal, struct, subprocess, sys, tempfile, termios, threading, time

# Shows each line at once, also in the log of a run that got stuck.
print = functools.partial(print, flush=True)

blt = os.path.abspath(sys.argv[1])
folder = tempfile.mkdtemp()
page = os.path.join(folder, "page.md")
with open(page, "w") as f:
    f.write("# First page\n\nGo to [the other](other.md).\n" + "\nSome text.\n" * 60 + "\n## The end\n")
with open(os.path.join(folder, "other.md"), "w") as f:
    f.write("# Second page\n")

# Stands in for an editor: takes a line from the keyboard and writes it to the file. Ctrl-C doesn't end it.
editor = os.path.join(folder, "nano")
with open(editor, "w") as f:
    f.write('#!/bin/sh\ntrap "echo CAUGHT" INT\nprintf "EDITOR %s" "$1"\nread typed || read typed\nprintf "\\n# %s\\n" "$typed" >> "$2"\n')
os.chmod(editor, 0o755)


# Stands in for a browser on Linux.
browser = os.path.join(folder, "xdg-open")
with open(browser, "w") as f:
    f.write('#!/bin/sh\necho SHOULD NOT SHOW\nprintf "%s" "$1" > "$(dirname "$0")/opened"\n')
os.chmod(browser, 0o755)


def start(*command):
    global pid, terminal
    pid, terminal = pty.fork()
    if pid == 0:
        os.environ.update(TERM="xterm-256color", VISUAL="", EDITOR=editor, XDG_CONFIG_HOME=os.path.join(folder, "config"), DISPLAY=":9", PATH=folder + ":" + os.environ["PATH"])
        os.chdir(folder)
        time.sleep(0.5)  # until the window has its size
        os.execvp(command[0], command)
    fcntl.ioctl(terminal, termios.TIOCSWINSZ, struct.pack("HHHH", 30, 100, 0, 0))


def expect(what, text, limit=10):
    """Waits until `text` has been drawn since the last key."""
    seen, end = b"", time.time() + limit
    while time.time() < end:
        if select.select([terminal], [], [], 0.1)[0]:
            try:
                seen += os.read(terminal, 65536)
            except OSError:
                break
        # Only what changed is drawn, so the cursor can jump between words.
        plain = re.sub(rb"\x1b\[[0-9;?]*[A-Za-z]", b" ", seen).decode("utf8", "replace")
        if text in " ".join(plain.split()) or text.encode() in seen:
            print("ok:", what)
            return
    sys.exit(f"failed: {what}: no {text!r} in {seen[-2000:]!r}")


def press(keys):
    os.write(terminal, keys.encode())


def pause(seconds):
    """Gives the program time to handle a key. Reads what it writes, because on macOS it soon has to wait for that, and
    then it takes the next keys together with this one."""
    end = time.time() + seconds
    while time.time() < end:
        if select.select([terminal], [], [], 0.05)[0]:
            try:
                os.read(terminal, 65536)
            except OSError:
                return


def wait(limit=10):
    """Waits until the program has ended, and returns its code. Reads the rest of what it writes, because on macOS a
    program can't end before that."""
    end = time.time() + limit
    while time.time() < end:
        if select.select([terminal], [], [], 0.05)[0]:
            try:
                os.read(terminal, 65536)
            except OSError:
                time.sleep(0.05)
        done, status = os.waitpid(pid, os.WNOHANG)
        if done:
            return os.waitstatus_to_exitcode(status)
    os.kill(pid, signal.SIGKILL)
    sys.exit(f"failed: still runs after {limit} seconds")


def quit():
    press("q"); ends("quits", 0)


def ends(what, code):
    expect("leaves the screen as it was", "\x1b[?1049l")
    status = wait()
    if status != code:
        sys.exit(f"failed: {what}: ended with {status}")
    print(f"ok: {what}")


start(blt, page)
expect("opens a file", "First page")
press("G"); expect("goes to the end", "The end")
press("g"); expect("goes back up", "First page")
press("l"); expect("finds a link", "other.md")
press("\r"); expect("opens the link", "Second page")
press("\x7f"); expect("goes back", "First page")
press("T"); expect("lists the themes", "bruise")
press("\x1b"); pause(0.5)
with open(page, "a") as f:
    f.write("\nOne more line.\n")
expect("shows changes", "Updated")
quit()

start(blt, page)
expect("opens a file again", "First page")
press("E"); expect("opens the editor at the line", "EDITOR +1")
press("Written there\r"); expect("comes back and shows the edit", "\x1b[?1049h")
press("G"); expect("goes to the new end", "Written there")
press("g"); expect("still has the keyboard", "First page")
quit()

os.makedirs(os.path.join(folder, "real", "inside"))
os.symlink(os.path.join("real", "inside"), os.path.join(folder, "link"))
with open(os.path.join(folder, "real", "page.md"), "w") as f:
    f.write("# The real one\n\ntext\n")
start(blt, "link/../page.md")
expect("goes through a link to a folder", "The real one")
pause(1)
press("E"); expect("still has the same file", "EDITOR +1")
press("Added here\r"); expect("comes back from the editor", "\x1b[?1049h")
with open(os.path.join(folder, "real", "page.md")) as f:
    if "Added here" not in f.read():
        sys.exit("failed: edited another file")
quit()

start(blt, page)
expect("opens a file once more", "First page")
press("E"); expect("opens the editor", "EDITOR +1")
press("\x03"); expect("leaves Ctrl-C to the editor", "CAUGHT")
press("After Ctrl-C\r"); expect("comes back from the editor", "\x1b[?1049h")
press("G"); expect("has the edit", "After Ctrl-C")
press("\x1b[200~a slow "); pause(0.4); press("quit\x1b[201~")
press("g"); expect("isn't ended by a slow paste", "First page")
os.kill(pid, signal.SIGTERM); ends("can be ended by another program", 128 + signal.SIGTERM)

start(blt, page)
expect("opens a file to search from", "First page")
press("s"); expect("asks what to search", "Search all files")
press("second PAGE"); expect("finds it in another file", "in 1 file")
press("\r"); expect("opens that file at the match", "1/1")
press("\x7f"); expect("goes back to the first file", "First page")
quit()

if sys.platform == "linux":
    with open(os.path.join(folder, "web.md"), "w") as f:
        f.write("# Web page\n\n[a](https://example.com/?a=1&b=%20;x)\n")
    start(blt, "web.md")
    expect("opens a file with a web link", "Web page")
    press("l"); expect("finds the web link", "example.com")
    press("\r"); expect("opens the browser", "Opened in your browser")
    pause(0.5)
    with open(os.path.join(folder, "opened")) as f:
        if f.read() != "https://example.com/?a=1&b=%20;x":
            sys.exit("failed: the browser got another address")
    press(":2"); expect("asks for a line", "line, or 50%")
    press("\x1b"); pause(0.3)
    quit()

class Quiet(http.server.SimpleHTTPRequestHandler):
    pages = {
        "/sub/deep.md": b"# Deep page\n\n[near](near.md)\n",
        "/sub/near.md": b"# Arrived\n",
        "/picture.md": b"\x89PNG\x00\x01",
    }

    def log_message(self, *_):
        pass

    def do_GET(self):
        if self.path == "/moved.md":
            self.send_response(302)
            self.send_header("Location", "/sub/deep.md")
            self.end_headers()
        elif self.path in self.pages:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(self.pages[self.path])
        else:
            super().do_GET()


script = 'PATH="$(dirname "$0"):$PATH"; eval "$("$0" --completions bash)"; COMP_WORDS=("$0" --use-theme b); COMP_CWORD=2; _blt "$0"; echo "${COMPREPLY[*]}"'
if subprocess.run(["bash", "-c", script, blt], capture_output=True, text=True).stdout != "blood bone bruise\n":
    sys.exit("failed: bash completes the names of themes")
print("ok: bash completes the names of themes")

site = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=folder))
threading.Thread(target=site.serve_forever, daemon=True).start()
address = f"http://127.0.0.1:{site.server_port}"
start(blt, address + "/page.md")
expect("opens a page from the web", "First page")
press("l"); expect("finds a link", "other.md")
press("\r"); expect("gets the page it leads to", "Second page")
press("\x7f"); expect("goes back", "First page")
press("E"); expect("has nothing to edit", "from the web")
quit()
start(blt, address + "/moved.md")
expect("follows a page that moved", "Deep page")
press("l"); expect("finds a link there", "near.md")
press("\r"); expect("starts links from where the page is now", "Arrived")
quit()
start(blt, address + "/picture.md")
expect("refuses a picture from the web", "isn't a text file")
wait()
start(blt, address + "/missing.md")
expect("says that there is no page", "There is no page to read at that address")
wait()

with open(os.path.join(folder, "long.md"), "w") as f:
    f.write("".join(f"## Part {i}\n\nBody {i}\n\n" for i in range(1, 60)))
start(blt, "long.md")
expect("opens a long file", "Part 1")
press("]]]]"); expect("goes down in it", "Part 5")
press("m"); expect("sets a bookmark", "Bookmark set")
press("]]"); expect("goes further down", "Part 7")
quit()
if os.stat(os.path.join(folder, "config", "bloodletter", "places")).st_mode & 0o77:
    sys.exit("failed: others can read the places")
start(blt, "long.md")
expect("opens it again where it was left", "Back where you left")
press("r"); expect("lists the bookmark", "long.md")
press("\r"); press("m"); expect("goes to the bookmark", "Bookmark removed")
quit()

os.makedirs(os.path.join(folder, "guides", "more"))
for name in "guides/start.md", "guides/more/deep.md":
    with open(os.path.join(folder, name), "w") as f:
        f.write("# Page of a guide\n")
with open(os.path.join(folder, "index.md"), "w") as f:
    f.write("# Index\n\n[all](guides/more)\n")
start(blt, "index.md")
expect("opens a page with a link to a folder", "Index")
press("l"); expect("finds the link", "guides/more")
press("\r"); expect("shows the folder", "deep.md")
press("j\r"); expect("opens the file in it", "of a guide")
quit()
os.makedirs(os.path.join(folder, ".hidden"))
with open(os.path.join(folder, "traps.md"), "w") as f:
    f.write("# Traps\n\n[a](.hidden) [b](/dev/zero) [c](gone)\n")
start(blt, "traps.md")
expect("opens a page with odd links", "Traps")
press("l\r"); expect("shows a hidden folder", "/.hidden")
press("e"); pause(0.3)
press("ll\r"); expect("doesn't read a device", "isn't a file")
press("l\r"); expect("says that a file is missing", "Can't open gone")
quit()

with open(os.path.join(folder, "wide.md"), "w") as f:
    f.write("# Wide\n\n```\n" + "0123456789" * 15 + "THE LAST PART\n```\n")
start(blt, "wide.md")
expect("wraps wide code", "↪")
press("w"); expect("keeps its lines whole", "›")
press("\x1b[C" * 12); expect("moves to its end", "LAST PART")
press("\x1b[D"); expect("moves back", "›")
quit()

project = os.path.join(folder, "project")
os.makedirs(os.path.join(project, "sub"))
git = ["git", "-C", project, "-c", "user.name=a", "-c", "user.email=a@example.com"]
with open(os.path.join(project, "notes.md"), "w") as f:
    f.write("# Notes\n\nfirst version\n")
for command in ["init", "-q"], ["add", "."], ["commit", "-q", "-m", "start"]:
    subprocess.run(git + command, check=True)
start(blt, "--diff")
expect("needs a project", "blt: ")
wait()
with open(os.path.join(project, "notes.md"), "w") as f:
    f.write("# Notes\n\nsecond version\n")
start("sh", "-c", 'cd project/sub && exec "$0" --diff HEAD', blt)
expect("shows the changes of a project", "1 file changed")
press("v"); expect("shows them side by side", "after on the right")
press("v"); pause(0.3)
press("]"); press("E"); expect("edits the file that changed", "EDITOR +")
press("And more\r"); expect("asks git again", "Updated")
press("l\r"); expect("opens the file itself", "Press backspace")
press("\x7f"); expect("goes back to the changes", "1 file changed")
quit()

start(blt, "page.md", "long.md")
expect("shows two tabs", "2 long.md")
press("2"); expect("goes to the second tab", "long.md Part")
press("<"); pause(0.3)
press("lO"); expect("opens a link in a tab", "2 other.md")
press("x"); expect("closes the tab", "First page")
quit()
start(blt, "page.md", "nothing.md")
expect("says which file is missing", "nothing.md")
wait()

draft = os.path.join(folder, "draft.md")
with open(draft, "w") as f:
    f.write("# Draft\n\nfirst\n")
start(blt, "draft.md")
expect("shows the page", "first")
press("i"); expect("shows its source", "ctrl-s save")
press("New: \r"); expect("takes text", "New:")
press("\x03"); expect("asks before it stops", "Save the changes?")
press("y"); expect("saves", "? help")
if not open(draft).read().startswith("New: \n# Draft"):
    sys.exit("failed: the text isn't in the file")
press("i"); expect("writes again", "ctrl-s save")
press("lost"); pause(0.3)
os.kill(pid, signal.SIGTERM)
ends("a signal stops it", 128 + 15)
if "lost" not in open(os.path.join(folder, "config", "bloodletter", "unsaved-draft.md")).read():
    sys.exit("failed: unsaved text is gone")

tasks = os.path.join(folder, "tasks.md")
with open(tasks, "w") as f:
    f.write("# Tasks\n\n- [x] first\n- [ ] second\n")
os.chmod(tasks, 0o640)
before = os.stat(tasks)
start(blt, "tasks.md")
expect("opens a list of tasks", "second")
press("ll"); expect("finds the box", "check this box")
press("\r"); expect("checks it", "Checked")
quit()
with open(tasks) as f:
    if f.read() != "# Tasks\n\n- [x] first\n- [x] second\n":
        sys.exit("failed: the file has something else")
after = os.stat(tasks)
if (after.st_ino, after.st_mode) != (before.st_ino, before.st_mode):
    sys.exit("failed: the file was replaced")

with open(os.path.join(folder, "box.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" width="160" height="80"><rect width="160" height="80" fill="#00ff00"/></svg>')
with open(os.path.join(folder, "art.md"), "w") as f:
    f.write("# Art\n\n![A box](box.svg)\n")
start(blt, "art.md")
expect("draws a picture", "▀" * 20)
quit()

settings = os.path.join(folder, "config", "bloodletter", "settings.toml")
with open(settings, "w") as f:
    f.write("line_numbers = true\nmouse = false\n")
with open(os.path.join(folder, "code.md"), "w") as f:
    f.write("# Code\n\n```\nfirst\nsecond\n```\n")
start(blt, "code.md")
expect("uses the settings", "2 second")
with open(settings, "w") as f:
    f.write("line_numbers = false\n")
expect("turns the mouse on when the settings change", "\x1b[?1002h")
quit()
with open(settings, "w") as f:
    f.write('light_theme = "bone"\n')
bone = "48;2;246;239;228m"
start(blt, "code.md")
expect("asks for the color of the terminal", "\x1b]11;?\x07")
press("\x1b]11;rgb:ffff/ffff/f0f0\x1b\\"); expect("uses the light theme", bone)
press("\x1b[?997;1n"); expect("asks again when the terminal changes", "\x1b]11;?\x07")
press("\x1b]11;rgb:0000/0000/0000\x07"); expect("goes back to the dark one", "48;2;20;9;14m")
press("E"); expect("opens the editor", "EDITOR +1")
press("x\r"); expect("asks for the color again after the editor", "\x1b]11;?\x07")
press("\x1b]11;rgb:ffff/ffff/ffff\x07"); expect("has the light theme again", bone)
quit()
os.remove(settings)

start("sh", "-c", 'cat page.md | "$0"', blt)
expect("reads from a pipe", "First page")
press("G"); expect("still has the keyboard", "The end")
press("g"); expect("goes back up", "First page")
press("l"); expect("finds a link", "other.md")
press("\r"); expect("opens the link", "Second page")
press("\x7f"); expect("goes back to the piped text", "First page")
quit()

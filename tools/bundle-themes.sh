#!/bin/sh
# Writes src/themes/bundled.blood from the themes folder, because Blood can't include files in a program by itself.
set -eu
cd "$(dirname "$0")/.."

literal() {
    printf '"'
    sed -e 's/\\/\\\\/g' -e 's/"/\\"/g' -e 's/\$/$$/g' "$1" | awk '{ printf "%s\\n", $0 }'
    printf '"'
}

count=$(ls themes/*.toml | wc -l | tr -d ' ')
{
    printf 'namespace bloodletter\n\n'
    printf '// Made by tools/bundle-themes.sh from the themes folder. Change the files there instead.\n\n'
    printf '/// The themes that ship with blt: their names and files.\n'
    printf 'pub const BUNDLED_THEMES: [(str, str); %s] = [\n' "$count"
    for file in themes/*.toml; do
        printf '    ("%s", ' "$(basename "$file" .toml)"
        literal "$file"
        printf '),\n'
    done
    printf ']\n\n/// The instructions for building a theme.\npub const THEME_GUIDE: str = '
    literal themes/AGENTS.md
    printf '\n'
} > src/themes/bundled.blood.new
mv src/themes/bundled.blood.new src/themes/bundled.blood

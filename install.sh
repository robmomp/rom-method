#!/bin/sh
set -eu
name=rom
if [ "${1:-}" = --standards ]; then name=rom-standardise; shift
elif [ "${1:-}" = --break-even ]; then name=rom-break-even; shift
elif [ "${1:-}" = --queue ]; then name=rom-queue; shift
elif [ "${1:-}" = --cash-cycle ]; then name=rom-cash-cycle; shift
elif [ "${1:-}" = --org ]; then name=rom-org; shift
elif [ "${1:-}" = --cadence ]; then name=rom-cadence; shift; fi
src=$(CDPATH='' cd "$(dirname "$0")/skills/$name" && pwd -P)
root="${HOME:?}/.agents/skills"
dest="$root/$name"
case "$*" in
  ""|--update) ;;
  *) echo "Usage: sh install.sh [--standards | --break-even | --queue | --cash-cycle | --org | --cadence] [--update]" >&2; exit 2 ;;
esac
mkdir -p "$root"
if [ -L "$dest" ]; then echo "Refusing to replace a symlink" >&2; exit 1; fi
if [ -e "$dest" ]; then
  if [ "$src" = "$(cd "$dest" && pwd -P)" ]; then echo "Already installed"; exit 0; fi
  if diff -qr "$src" "$dest" >/dev/null; then echo "Already up to date"; exit 0; fi
  if [ "${1:-}" != --update ] || ! grep -qx "name: $name" "$dest/SKILL.md"; then
    echo "Existing folder left untouched. Check it before retrying the same command with --update" >&2
    exit 1
  fi
fi
stage=$(mktemp -d "$root/.rom-stage.XXXXXXXX")
cp -R "$src" "$stage/$name"
backup=''
if [ -d "$dest" ]; then
  mkdir -p "$HOME/.agents/rom-backups"
  backup=$(mktemp -d "$HOME/.agents/rom-backups/update.XXXXXXXX")
  mv "$dest" "$backup/$name"
  echo "Previous version saved in $backup/$name"
fi
if ! mv "$stage/$name" "$dest"; then
  if [ -n "$backup" ]; then mv "$backup/$name" "$dest"; fi
  exit 1
fi
rmdir "$stage"
echo "Installed $dest."
echo "In an assistant that reads $root, start a new session and ask it to use the $name skill."

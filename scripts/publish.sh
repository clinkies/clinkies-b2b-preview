#!/bin/sh
# Build, validate, commit and push this project to its existing GitHub Pages branch.
set -eu
cd "$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
expected='https://github.com/clinkies/clinkies-b2b-preview.git'
if [ "$(git remote get-url origin)" != "$expected" ] || [ "$(git remote get-url --push origin)" != "$expected" ]; then
  echo 'Stopped: origin is not the Clinkies preview repository.' >&2
  exit 1
fi
if [ "$(git branch --show-current)" != 'main' ]; then
  echo 'Stopped: switch to the main branch before publishing.' >&2
  exit 1
fi
python3 scripts/build.py
python3 scripts/test_indexing.py
python3 scripts/check_site.py
python3 scripts/check_home_redesign.py
python3 scripts/check_editorial_site.py
git diff --check
git fetch origin main
if ! git merge-base --is-ancestor origin/main HEAD; then
  echo 'Stopped: GitHub contains changes not yet merged locally. Review and merge them before publishing.' >&2
  exit 1
fi
git add --all
if ! git diff --cached --quiet; then
  git commit -m "${1:-Update Clinkies brand website}"
fi
git push origin main
printf '\nPushed to GitHub. GitHub Pages will now build the preview.\n'

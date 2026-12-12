#!/bin/sh
# Builds the storymap for library.oceanstream.io/oceanlab-storymap/ and copies it to the
# server, into a folder apart from the library docs', whose own deploy replaces theirs.
# Builds into a temporary folder, so dist/ stays as it is.
set -eu

host=${DEPLOY_HOST:-ubuntu@13.61.98.20}
target=/var/www/library.oceanstream.io/stories/oceanlab-storymap

root=$(cd "$(dirname "$0")/../.." && pwd)
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT

cd "$root"
npx postdoc check
STORY_BASE=/oceanlab-storymap/ npm run build -- --out-dir "$build"

# --delay-updates puts the new files in place together, at the end of the copy.
rsync -rlz --checksum --delete-after --delay-updates --exclude .DS_Store --chmod=Du=rwx,Dgo=rx,Fu=rw,Fgo=r "$build/" "$host:$target/"

echo "Deployed to https://library.oceanstream.io/oceanlab-storymap/"

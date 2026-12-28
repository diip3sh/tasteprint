#!/bin/sh
# Builds Magpie for other people. `./release.sh` only makes the files, in build/release. `./release.sh publish` also puts
# them online, in the public repository homebrew-tap of $OWNER. The source is in the repository magpie, and this does not touch it.
set -eu
cd "$(dirname "$0")"
owner=${OWNER:?"Say whose GitHub account it goes to, such as OWNER=name ./release.sh"}
version=$(plutil -extract CFBundleShortVersionString raw app/Info.plist)
out=build/release
zip=$out/Magpie-$version.zip

grep -q "\"magpie\", \"$version\"" magpie/server.blood || { echo "magpie/server.blood has another version than app/Info.plist." >&2; exit 1; }

./build.sh
rm -rf "$out"
mkdir -p "$out/Casks"
ditto -c -k --norsrc --noextattr --keepParent build/Magpie.app "$zip"
fill() { sed -e "s/@VERSION@/$version/" -e "s/@SHA256@/$(shasum -a 256 "$zip" | cut -d' ' -f1)/" -e "s/@OWNER@/$owner/g" "$1" > "$2"; }
fill release/magpie.rb "$out/Casks/magpie.rb"
fill release/README.md "$out/README.md"
fill release/notes.md "$out/notes.md"
echo "Made $zip"
[ "${1:-}" = publish ] || exit 0

# Whichever account is active, only this command uses $OWNER's.
GH_TOKEN=$(gh auth token --user "$owner")
export GH_TOKEN
repo=$owner/homebrew-tap
if gh release view "magpie-$version" --repo "$repo" >/dev/null 2>&1; then
    echo "Version $version is already out. Raise it in app/Info.plist first." >&2
    exit 1
fi
gh repo view "$repo" >/dev/null 2>&1 || gh repo create "$repo" --public --description "Magpie, for Homebrew" >/dev/null
# GitHub's own address for the account, so that no real one is made public.
address=$(gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"')
# $TRAILER, when it is set, ends every commit message.
put() {
    old=$(gh api "repos/$repo/contents/$1" --jq .sha 2>/dev/null) || old=
    gh api --method PUT "repos/$repo/contents/$1" -f message="$2${TRAILER:+

$TRAILER}" -f content="$(base64 -i "$out/$1")" ${old:+-f sha="$old"} \
        -f "committer[name]=$owner" -f "committer[email]=$address" -f "author[name]=$owner" -f "author[email]=$address" >/dev/null
}
put README.md "Describe Magpie $version"
gh release create "magpie-$version" "$zip" --repo "$repo" --title "Magpie $version" \
    --notes-file "$out/notes.md" >/dev/null
# Last, so that the cask never points at a file that is not there yet.
put Casks/magpie.rb "Release Magpie $version"
echo "Published https://github.com/$repo"

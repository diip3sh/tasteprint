#!/bin/sh
# Builds build/Tasteprint.app.
set -eu
cd "$(dirname "$0")"
PATH="$HOME/.blood/bin:$PATH"

app=build/Tasteprint.app
icons=build/Tasteprint.iconset
rm -rf "$app" "$icons"
mkdir -p "$app/Contents/MacOS" "$app/Contents/Resources" "$icons"

blood build tasteprint.main --release -o "$app/Contents/MacOS/tasteprint"
# Draws pages in a process of its own. The app looks for it beside itself.
blood build capture.main --release -o "$app/Contents/MacOS/tasteprint-page"
cp app/Info.plist "$app/Contents/Info.plist"
# The licence of the icons asks for this.
cp design/mock/icons/CREDITS.md "$app/Contents/Resources/Icon credits.md"
# So does the licence of Blood, whose standard library is part of the app.
blood_home=$(dirname "$(readlink -f "$(command -v blood)")")
mkdir "$app/Contents/Resources/Licences"
for notice in LICENSE THIRD-PARTY-NOTICES.md UNICODE-LICENSE.txt; do
    cp "$blood_home/$notice" "$app/Contents/Resources/Licences/Blood $notice"
done

for size in 16 32 128 256 512; do
    sips -s format png -z $size $size app/icon.svg --out "$icons/icon_${size}x${size}.png" >/dev/null
    sips -s format png -z $((size * 2)) $((size * 2)) app/icon.svg --out "$icons/icon_${size}x${size}@2x.png" >/dev/null
done
iconutil -c icns "$icons" -o "$app/Contents/Resources/Tasteprint.icns"
rm -rf "$icons"

codesign --force --sign - "$app/Contents/MacOS/tasteprint-page"
codesign --force --sign - "$app"
echo "Built $app"

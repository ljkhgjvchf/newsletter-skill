#!/bin/bash
# Render an email at phone (390px) and desktop (600px) width.
#   bash preview.sh email.html            -> email-390.png, email-600.png next to it
# Chrome headless can't make a window narrower than ~500px, so the phone view uses an iframe.
set -e
F="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; B="${F%.html}"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W=$(mktemp -d)/wrap.html
echo "<html><body style=\"margin:0\"><iframe src=\"file://$F\" style=\"width:390px;height:4000px;border:0\"></iframe></body></html>" > "$W"
"$C" --headless --disable-gpu --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=2 --window-size=600,4000 --screenshot="$B-390.png" "file://$W" >/dev/null 2>&1
"$C" --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=600,4000 --screenshot="$B-600.png" "file://$F" >/dev/null 2>&1
python3 - "$B-390.png" <<'P'
import sys; from PIL import Image
p=sys.argv[1]; im=Image.open(p); im=im.crop((0,0,780,im.height)); h=im.height//2
im.crop((0,0,780,h)).save(p.replace('.png','-a.png')); im.crop((0,h,780,im.height)).save(p.replace('.png','-b.png'))
P
echo "$B-390-a.png $B-390-b.png $B-600.png"

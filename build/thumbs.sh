#!/bin/sh
# Download YouTube thumbnails for every video in build/media/*.json into images/video/<id>.jpg
cd "$(dirname "$0")/.." || exit 1
mkdir -p images/video
python3 -I -c "
import json,glob
for f in sorted(glob.glob('build/media/*.json')):
  for x in json.load(open(f)):
    if x.get('video'): print(x['video']['id'])
" | while read -r id; do
  out="images/video/$id.jpg"
  [ -s "$out" ] && continue
  curl -s -f -o "$out" "https://i.ytimg.com/vi/$id/hqdefault.jpg" || { rm -f "$out"; echo "no thumb: $id"; }
done
ls images/video | wc -l

#!/bin/bash
export PATH="/home/box/wine/wine-11.21-staging-amd64-wow64/bin:$PATH" WINEPREFIX="/home/box/.wine-mt5" WINEDLLOVERRIDES="mscoree,mshtml=" DISPLAY="${DISPLAY:-:3}"
cd /home/box/.wine-mt5/drive_c/winpy
for s in mtf_ro live_snapshot_ro status_ro; do
  timeout 120 wine 'C:\winpy\python.exe' "C:\\winpy\\$s.py" 2>&1 | grep -v fixme | tail -6; echo "== $s"
done

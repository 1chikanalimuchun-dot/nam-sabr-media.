#!/bin/bash
# Restores the pipeline into the fixed paths the code expects.
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p /home/claude/b /home/claude/m /home/claude/n /home/claude/h /home/claude/work /mnt/user-data/uploads
cp -r $R/pipeline/b/. /home/claude/b/
cp -r $R/pipeline/m/. /home/claude/m/
cp -r $R/pipeline/n/. /home/claude/n/
cp -r $R/pipeline/h/. /home/claude/h/
cp $R/assets/logo.png /mnt/user-data/uploads/3e890af4-image.png
echo setup ok

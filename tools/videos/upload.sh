#!/usr/bin/env bash
# Upload the created videos to YouTube, with their description and subtitles.
#   ./tools/videos/upload.sh [build/videos/admin_guide/00-toc.mp4 ...] [--playlist TITLE] [--privacy private|unlisted|public] [--dry-run]
set -euo pipefail

source "$(dirname "${BASH_SOURCE[0]}")/venv.sh"
exec "$venv/bin/python" "$here/upload.py" "$@"

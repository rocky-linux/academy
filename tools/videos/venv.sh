# Python environment, updated when requirements.txt changes. Sourced by build.sh and upload.sh.
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
work=$(cd "$here/../.." && pwd)/build/videos
venv=$work/venv
if ! cmp -s "$here/requirements.txt" "$venv/requirements.txt"; then
  echo "==> Preparing the Python environment"
  mkdir -p "$work"
  python3.12 -m venv "$venv"
  "$venv/bin/pip" install --quiet --disable-pip-version-check -r "$here/requirements.txt"
  cp "$here/requirements.txt" "$venv/requirements.txt"
fi

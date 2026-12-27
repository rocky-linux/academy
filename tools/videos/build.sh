#!/usr/bin/env bash
# Install what is missing, then create a training video from a scenario.
#   ./tools/videos/build.sh scenario/admin_guide/01-presentation-1-history.md [--scene N] [--voice NAME] [--jobs N]
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
work=$(cd "$here/../.." && pwd)/build/videos
venv=$work/venv
models=$work/models

# --- RPM packages, only if they are missing
packages=()
command -v python3.12 >/dev/null || packages+=(python3.12)
command -v chromium-browser >/dev/null || command -v google-chrome >/dev/null || packages+=(chromium)
if ((${#packages[@]})); then
  echo "==> Installing RPM packages: ${packages[*]}"
  sudo=sudo
  if ((EUID == 0)); then sudo=; fi
  # On Rocky Linux, chromium comes from EPEL.
  if [[ " ${packages[*]} " == *" chromium "* ]] && ! grep -q '^ID=fedora' /etc/os-release; then
    $sudo dnf install -y epel-release
  fi
  $sudo dnf install -y "${packages[@]}"
fi

# --- Python environment, updated when requirements.txt changes
if ! cmp -s "$here/requirements.txt" "$venv/requirements.txt"; then
  echo "==> Preparing the Python environment"
  mkdir -p "$work"
  python3.12 -m venv "$venv"
  "$venv/bin/pip" install --quiet --disable-pip-version-check -r "$here/requirements.txt"
  cp "$here/requirements.txt" "$venv/requirements.txt"
fi

# --- Voice model and font, with their checksums
fetch() { # file sha256 url
  [[ -f $models/$1 ]] && return
  echo "==> Downloading $1"
  mkdir -p "$models"
  curl --fail --location --progress-bar --output "$models/$1.part" "$3"
  echo "$2  $models/$1.part" | sha256sum --check --quiet
  mv "$models/$1.part" "$models/$1"
}
kokoro=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1
fetch kokoro-v1.0.onnx beb0d1848dee9a49da392cc3df26958d46cfa35d321edf434f52949153f0df3a "$kokoro/kokoro-v1.0.onnx"
fetch voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d "$kokoro/voices-v1.0.bin"
fetch RedHatDisplay.ttf 46c9d4c4a2415e7e72020b318f5cda2bcbc9018d78b1a67e480a76d8d6e4b379 \
  "https://raw.githubusercontent.com/google/fonts/83df0b8fc0ec29f9f364076866881de40ddd60ac/ofl/redhatdisplay/RedHatDisplay%5Bwght%5D.ttf"
fetch RedHatMono.ttf 253377ac29ccce89cb1b5fb297c69812ffe993b0c436322b3656323ff30fd14f \
  "https://raw.githubusercontent.com/google/fonts/83df0b8fc0ec29f9f364076866881de40ddd60ac/ofl/redhatmono/RedHatMono%5Bwght%5D.ttf"

exec "$venv/bin/python" "$here/make_video.py" "$@"

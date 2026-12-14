#!/usr/bin/env bash
FORMLIT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export FORMLIT_ROOT
fl_say() { printf '[formlit] %s\n' "$*"; }
fl_die() { printf '[formlit] error: %s\n' "$*" >&2; exit 1; }
fl_os() {
  case "$(uname -s 2>/dev/null)" in
    Darwin) echo macos ;;
    Linux) echo linux ;;
    MINGW*|MSYS*|CYGWIN*) echo windows ;;
    *) echo unknown ;;
  esac
}
fl_python_arch() {
  "$1" -c "import platform; print(platform.machine())" 2>/dev/null
}
fl_apple_silicon() {
  [ "$(uname -s)" = Darwin ] || return 1
  [ "$(uname -m)" = arm64 ] || [ "$(sysctl -n hw.optional.arm64 2>/dev/null)" = 1 ]
}
# fl_python_ok EXE: EXE is a Python formlit supports here (3.12 to 3.14; 3.12 to 3.13 for an x86_64 Python on a Mac,
# where onnxruntime and rawpy publish no wheels for 3.14).
fl_python_ok() {
  local top=14
  if [ "$(uname -s)" = Darwin ] && [ "$(fl_python_arch "$1")" = x86_64 ]; then top=13; fi
  "$1" -c "import sys; raise SystemExit(0 if (3, 12) <= sys.version_info[:2] <= (3, $top) else 1)" 2>/dev/null
}
fl_python() {
  local c pass
  for pass in native any; do
    for c in python3.14 python3.13 python3.12 python3; do
      command -v "$c" >/dev/null 2>&1 && fl_python_ok "$c" || continue
      if [ "$pass" = native ] && fl_apple_silicon && [ "$(fl_python_arch "$c")" != arm64 ]; then continue; fi
      echo "$c"
      return 0
    done
  done
  return 1
}
# fl_drive_check: stops with a sentence when this copy of formlit sits on a drive a source install cannot work on.
# exFAT and FAT drives hold no symbolic links, which npm makes in node_modules/.bin on macOS and Linux, and a drive
# mounted read-only (NTFS on a Mac) takes no install at all. Catalogs, photos and AI models can still live there.
fl_drive_check() {
  local py fs ro name
  py="$(fl_python 2>/dev/null)" || return 0
  read -r ro fs name <<FL_DRIVE
$("$py" -c "import sys; sys.path.insert(0, sys.argv[1]); from app.services import drives; v = drives.info(sys.argv[2]); print(int(v['readOnly']), v['filesystem'] or '-', v['name'])" "$FORMLIT_ROOT/backend" "$FORMLIT_ROOT" 2>/dev/null)
FL_DRIVE
  [ -n "$fs" ] || return 0
  if [ "$ro" = 1 ]; then
    fl_die "this formlit folder is on $name, which is read-only here ($fs), so nothing can be installed into it. Copy the formlit folder to your main drive and install there; catalogs, photos and AI models can still live on $name if it can be written."
  fi
  case "$fs" in
    exfat|msdos|vfat|fat|fat32)
      if [ "$(fl_os)" != windows ]; then
        fl_die "this formlit folder is on $name, an ${fs} drive. npm cannot install the window there on macOS or Linux, because ${fs} drives hold no symbolic links. Keep the formlit folder on your main drive (or an APFS, HFS+ or ext4 drive) and point catalogs, imports and the AI models folder at $name from inside formlit."
      fi ;;
  esac
}
fl_venv() {
  [ -f "$FORMLIT_ROOT/backend/venv/bin/activate" ] || fl_die "engine venv missing, run ./formlit install"
  # shellcheck disable=SC1091
  source "$FORMLIT_ROOT/backend/venv/bin/activate"
}
fl_target_triple() {
  if [ -n "${FORMLIT_TARGET:-}" ]; then echo "$FORMLIT_TARGET"; return 0; fi
  command -v rustc >/dev/null 2>&1 || return 1
  rustc -vV | awk '/^host:/ {print $2}'
}
fl_exe() { [ "$(fl_os)" = windows ] && echo ".exe" || echo ""; }
fl_rust_env() {
  [ -d "$HOME/.cargo/bin" ] && PATH="$HOME/.cargo/bin:$PATH"
  export PATH
  unset RUSTC RUSTC_WORKSPACE_WRAPPER RUSTFLAGS CARGO_ENCODED_RUSTFLAGS CARGO_BUILD_RUSTFLAGS CARGO_BUILD_TARGET CARGO_TARGET_DIR CARGO_BUILD_TARGET_DIR CARGO_BUILD_RUSTC
  export RUSTC_WRAPPER="" CARGO_BUILD_RUSTC_WRAPPER=""
  if command -v rustup >/dev/null 2>&1 && rustup toolchain list 2>/dev/null | grep -q '^stable'; then
    export RUSTUP_TOOLCHAIN="${FORMLIT_RUST_TOOLCHAIN:-stable}"
  fi
}
fl_rust_fresh() {
  local target="$FORMLIT_ROOT/src-tauri/target" now
  now="$(rustc -vV 2>/dev/null | tr '\n' ' ')"
  if [ -d "$target/release" ] && [ "$(cat "$target/.formlit-rustc" 2>/dev/null)" != "$now" ]; then
    fl_say "the Rust compiler differs from the one that built src-tauri/target; cleaning it"
    ( cd "$FORMLIT_ROOT/src-tauri" && cargo clean )
  fi
  mkdir -p "$target"
  printf '%s' "$now" > "$target/.formlit-rustc"
}

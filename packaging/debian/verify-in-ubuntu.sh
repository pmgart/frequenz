#!/usr/bin/env bash
# Build the FREQUENZ Beta .deb (package frequenz-beta) and check it in a clean Ubuntu 26.04 container.
#
#   packaging/debian/verify-in-ubuntu.sh [docker|podman] [image]
#
# The source tarball is made from the working tree (tracked files plus new files that git does not
# ignore). Commit first. Outputs go to $FREQUENZ_DEB_OUT (default: ~/frequenz-deb-out): the .deb, the
# source tarball (the GPL requires the source to go with any binary you share) and SHA256SUMS.
set -euo pipefail

ENGINE="${1:-docker}"
IMAGE="${2:-ubuntu:26.04}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
VERSION="$(sed -n 's/^version = "\(.*\)"/\1/p' "$ROOT/pyproject.toml" | head -n 1)"
OUT="${FREQUENZ_DEB_OUT:-$HOME/frequenz-deb-out}"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
# Rootless podman maps container root to the invoking host user; only docker needs the chown.
CHOWN_OUT=1
if [ "$ENGINE" = "podman" ]; then CHOWN_OUT=0; fi
DNS_ARGS=()
if [ -n "${FREQUENZ_DNS:-}" ]; then DNS_ARGS=(--dns "$FREQUENZ_DNS"); fi

mkdir -p "$OUT"
rm -f "$OUT"/frequenz-beta_* "$OUT"/frequenz-beta-*.tar.gz "$OUT"/SHA256SUMS
(cd "$ROOT" && git ls-files -z -co --exclude-standard |
    tar --null -T - --transform "s,^,frequenz-beta-$VERSION/," -czf "$WORK/frequenz-beta_$VERSION.orig.tar.gz")
cp "$WORK/frequenz-beta_$VERSION.orig.tar.gz" "$OUT/"
echo "source: frequenz-beta_$VERSION.orig.tar.gz ($(tar -tzf "$WORK/frequenz-beta_$VERSION.orig.tar.gz" | wc -l) entries)"

"$ENGINE" run --rm "${DNS_ARGS[@]}" \
    -e "VERSION=$VERSION" \
    -e "HOST_UID=$(id -u)" \
    -e "HOST_GID=$(id -g)" \
    -e "CHOWN_OUT=$CHOWN_OUT" \
    -v "$WORK:/work:ro,z" \
    -v "$OUT:/out:z" \
    "$IMAGE" bash -euo pipefail -c '
export DEBIAN_FRONTEND=noninteractive
echo "== $(. /etc/os-release && echo "$PRETTY_NAME")"
if [ "$CHOWN_OUT" = "1" ]; then trap "chown -R $HOST_UID:$HOST_GID /out || true" EXIT; fi
apt-get update -qq
apt-get install -y -qq --no-install-recommends devscripts equivs dpkg-dev > /dev/null
mkdir -p /build && tar -xzf "/work/frequenz-beta_$VERSION.orig.tar.gz" -C /build
cd "/build/frequenz-beta-$VERSION"
cp -r packaging/debian debian
echo "== build dependencies"
mk-build-deps -i -r -t "apt-get -y -qq --no-install-recommends" debian/control > /tmp/mkdeps.log 2>&1 || { tail -n 40 /tmp/mkdeps.log; exit 1; }
echo "== dpkg-buildpackage (the build also runs the tests and the desktop-file check)"
dpkg-buildpackage -us -uc -b > /tmp/build.log 2>&1 || { tail -n 80 /tmp/build.log; exit 1; }
grep -E "passed|failed" /tmp/build.log | tail -n 1
cp /build/frequenz-beta_*.deb /out/
echo "== install the .deb with its dependencies"
apt-get install -y -qq --no-install-recommends /out/frequenz-beta_*.deb > /tmp/install.log 2>&1 || { tail -n 40 /tmp/install.log; exit 1; }
dpkg -s frequenz-beta | grep -E "^(Package|Version|Architecture):"
if dpkg -c /out/frequenz-beta_*.deb | grep -E "[.](sqlite|apk)$" | grep -v -E "/frequenzradio/data/beta/(checked-tier|reviews|review-history)[.]sqlite$"; then echo "FAIL: user catalog or APK inside the package"; exit 1; fi
grep -q "LAPS AB" /usr/share/doc/frequenz-beta/copyright && echo "package checked: copyright names LAPS AB; only the three bundled data files are SQLite"
desktop-file-validate /usr/share/applications/se.laps.Frequenz.Beta.desktop && echo "desktop file: valid"
echo "== installed program files equal the source tree"
PKG=$(python3 -c "import frequenzradio, os; print(os.path.dirname(frequenzradio.__file__))")
(cd frequenzradio && find . -type f ! -name "*.pyc" ! -path "*/__pycache__/*" | sort) > /tmp/src.list
bad=0; while read -r f; do cmp -s "frequenzradio/$f" "$PKG/$f" || { echo "differs or missing: $f"; bad=1; }; done < /tmp/src.list
test "$bad" = 0 && echo "installed frequenzradio/: $(wc -l < /tmp/src.list) files identical to the source"
test "$bad" = 0
echo "== first start: catalog from the bundled data, as a new user"
useradd -m tester
su tester -c "frequenz-beta stats" | tee /tmp/stats.log
grep -q "^stations: *185$" /tmp/stats.log
su tester -c "frequenz-beta search Seattle" > /tmp/search.log
sed -n "1,3p" /tmp/search.log
grep -q "^kexp " /tmp/search.log && grep -q "^rb-" /tmp/search.log || { echo "FAIL: search must find Verified and Checked stations"; exit 1; }
echo "search: $(wc -l < /tmp/search.log) Seattle results, Verified and Checked"
test -s /home/tester/.local/share/frequenz-beta/local-station-index.sqlite && echo "user catalog created in ~/.local/share/frequenz-beta"
echo "== frequenz-beta doctor (no display in the container, so the display line is expected to warn)"
su tester -c "frequenz-beta doctor" || true
echo "== window start-up under Xvfb"
apt-get install -y -qq xvfb xauth > /dev/null
chown tester /out
su tester -c "FREQUENZ_SNAPSHOT=/out/frequenz-window.png FREQUENZ_SNAPSHOT_AFTER=8 timeout 120 xvfb-run -a sh -c \"frequenz-beta > /tmp/window.log 2>&1\""
test -s /out/frequenz-window.png
if grep -q Traceback /tmp/window.log; then echo "FAIL: traceback during start-up"; cat /tmp/window.log; exit 1; fi
if grep -E -i "unavailable|could not be found" /tmp/window.log; then echo "FAIL: app data missing at start-up"; cat /tmp/window.log; exit 1; fi
test -s /home/tester/.local/state/frequenz-catalog/experimental-review/reports.sqlite && echo "review history seeded in ~/.local/state"
echo "window start-up: exit 0, snapshot written, no traceback"
if grep -q "3D globe disabled" /tmp/window.log; then echo "OpenGL: no usable context under Xvfb, so the fallback was shown (expected here)"; else echo "OpenGL: context available, no fallback"; fi
'
(cd "$OUT" && sha256sum frequenz-beta_*.deb "frequenz-beta_$VERSION.orig.tar.gz" > SHA256SUMS)
echo "outputs in $OUT:"
ls -1 "$OUT" | grep -v "[.]png$" || true
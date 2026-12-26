#!/usr/bin/env bash
# build.sh <the .deb and .pkg.tar.zst files of the newest hakobune and hakobune-server>
# Makes the signed apt and pacman repositories in site/ from them: what isn't named is no longer offered. Needs docker (DOCKER_ON=<ssh host> uses
# another computer's, which only ever sees the packages, never the key). GNUPGHOME: the folder with the signing key.
set -euo pipefail
cd "$(dirname "$0")"
for p in hakobune hakobune-server; do for e in linux.deb x86_64.pkg.tar.zst; do
  [ "$(printf '%s\n' "$@" | grep -c "/$p-[0-9.]*[0-9]-\(1-\)\?$e$")" = 1 ] || { echo "name exactly one $p …$e"; exit 1; }; done; done
export GNUPGHOME=${GNUPGHOME:-$HOME/.config/zangetsu-packages-gpg}
run() { if [ -n "${DOCKER_ON:-}" ]; then ssh "$DOCKER_ON" "$(printf '%q ' docker run --rm -i "$@")"; else docker run --rm -i "$@"; fi; }
sign() { gpg --batch --yes --quiet "$@"; }
rm -rf site; mkdir -p site/apt/pool site/arch/x86_64
gpg --export "zangetsu packages" > site/zangetsu.gpg
for f in "$@"; do case $f in *.deb) cp "$f" site/apt/pool/;; *) cp "$f" site/arch/x86_64/;; esac; done

# apt: the lists of what is there, then their signature
tar -C site/apt -c . | run debian:stable-slim sh -ec '
  exec 3>&1 >&2; apt-get -qq update; apt-get -qq install -y apt-utils >/dev/null
  mkdir /r; cd /r; tar x; d=dists/stable; mkdir -p $d/main/binary-amd64
  apt-ftparchive packages pool > $d/main/binary-amd64/Packages; gzip -9kn $d/main/binary-amd64/Packages
  apt-ftparchive -o APT::FTPArchive::Release::Origin=zangetsu -o APT::FTPArchive::Release::Label=zangetsu \
    -o APT::FTPArchive::Release::Suite=stable -o APT::FTPArchive::Release::Codename=stable \
    -o APT::FTPArchive::Release::Architectures=amd64 -o APT::FTPArchive::Release::Components=main release $d > /Release
  mv /Release $d/Release; tar c dists >&3' | tar -C site/apt -x
( cd site/apt/dists/stable; sign --clearsign -o InRelease Release; sign -abs -o Release.gpg Release )

# pacman: the packages are signed first, their signatures go into the list, then the list is signed
( cd site/arch/x86_64; for f in *.zst; do sign -b "$f"; done )
tar -C site/arch/x86_64 -c . | run archlinux:latest sh -ec '
  exec 3>&1 >&2; mkdir /r; cd /r; bsdtar xf -; repo-add -q --include-sigs zangetsu.db.tar.gz *.pkg.tar.zst; rm -f zangetsu.db zangetsu.files
  mv zangetsu.db.tar.gz zangetsu.db; mv zangetsu.files.tar.gz zangetsu.files; bsdtar cf - zangetsu.db zangetsu.files >&3' | tar -C site/arch/x86_64 -x
( cd site/arch/x86_64; for f in zangetsu.db zangetsu.files; do sign -b "$f"; done )
touch site/.nojekyll
find site -type f -printf '%8s %P\n' | sort -k2

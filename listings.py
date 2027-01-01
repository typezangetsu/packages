#!/usr/bin/env python3
"""listings.py <Hakobune version>
Writes the AUR packages (aur/) and the winget entry (winget/) for a published release, with the checksums GitHub gives
for their files. The .SRCINFO files are made by makepkg: see check-listings.yml, or `makepkg --printsrcinfo > .SRCINFO`."""
import json, pathlib, sys, urllib.request

here = pathlib.Path(__file__).parent
hakobune, = sys.argv[1:]
MAINTAINER = "# Maintainer: zangetsu <60714832+typezangetsu@users.noreply.github.com>"


def release(repo, version):
    with urllib.request.urlopen(f"https://api.github.com/repos/typezangetsu/{repo}/releases/tags/v{version}", timeout=30) as r:
        r = json.load(r)
    return r["published_at"][:10], {a["name"]: a["digest"].removeprefix("sha256:") for a in r["assets"]}


day, files = release("hakobune", hakobune)

(here / "aur/hakobune-bin/PKGBUILD").write_text(f'''{MAINTAINER}
pkgname=hakobune-bin
pkgver={hakobune}
pkgrel=1
pkgdesc="An ark for the things you own: games, consoles, films, music, books and graphic novels"
arch=(x86_64)
url="https://hakobune.app"
license=(AGPL-3.0-or-later)
depends=(cairo dbus gdk-pixbuf2 glib2 glibc gtk3 hicolor-icon-theme libgcc libsoup3 webkit2gtk-4.1)
provides=(hakobune)
conflicts=(hakobune)
options=(!strip !debug)
source=("https://github.com/typezangetsu/hakobune/releases/download/v$pkgver/hakobune-$pkgver-linux.deb")
noextract=("hakobune-$pkgver-linux.deb")
sha256sums=('{files[f"hakobune-{hakobune}-linux.deb"]}')

package() {{
  bsdtar -xOf "hakobune-$pkgver-linux.deb" 'data.tar*' | bsdtar -xf - -C "$pkgdir"
  ln -s hakobune "$pkgdir/usr/bin/hako" # the short name
}}
''')
(here / "aur/hakobune-server-bin/PKGBUILD").write_text(f'''{MAINTAINER}
pkgname=hakobune-server-bin
pkgver={hakobune}
pkgrel=1
pkgdesc="Self-hosted server of Hakobune, the catalogue for games, consoles, films, music and books"
arch=(x86_64)
url="https://hakobune.app/#server"
license=(AGPL-3.0-or-later)
depends=(glibc libgcc)
provides=(hakobune-server)
conflicts=(hakobune-server)
backup=(etc/hakobune-server.conf)
install=hakobune-server.install
options=(!strip !debug)
source=("https://github.com/typezangetsu/hakobune/releases/download/v$pkgver/hakobune-server-$pkgver-linux.deb")
noextract=("hakobune-server-$pkgver-linux.deb")
sha256sums=('{files[f"hakobune-server-{hakobune}-linux.deb"]}')

package() {{
  bsdtar -xOf "hakobune-server-$pkgver-linux.deb" 'data.tar*' | bsdtar -xf - -C "$pkgdir"
}}
''')

ID, SCHEMA = "zangetsu.Hakobune", "1.28.0"
setup = f"hakobune-{hakobune}-windows-setup.exe"
for old in (here / "winget").glob("*.yaml"):
    old.unlink()


def manifest(name, kind, body):
    (here / "winget" / name).write_text(
        f"# yaml-language-server: $schema=https://aka.ms/winget-manifest.{kind}.{SCHEMA}.schema.json\n\n"
        f"PackageIdentifier: {ID}\nPackageVersion: {hakobune}\n{body}ManifestType: {kind}\nManifestVersion: {SCHEMA}\n")


manifest(f"{ID}.yaml", "version", "DefaultLocale: en-US\n")
manifest(f"{ID}.installer.yaml", "installer", f'''InstallerType: nullsoft
Scope: user
UpgradeBehavior: install
ProductCode: Hakobune
ReleaseDate: {day}
Installers:
- Architecture: x64
  InstallerUrl: https://github.com/typezangetsu/hakobune/releases/download/v{hakobune}/{setup}
  InstallerSha256: {files[setup].upper()}
''')
manifest(f"{ID}.locale.en-US.yaml", "defaultLocale", f'''PackageLocale: en-US
Publisher: zangetsu
PublisherUrl: https://zangetsu.dev
PublisherSupportUrl: https://github.com/typezangetsu/hakobune/issues
PackageName: Hakobune
PackageUrl: https://hakobune.app
License: AGPL-3.0-or-later
LicenseUrl: https://github.com/typezangetsu/hakobune/blob/main/LICENSE
PrivacyUrl: https://hakobune.app/privacy
ShortDescription: "An ark for the things you own: games, consoles, films, music, books and graphic novels"
Description: |-
  Hakobune keeps track of a collection: games, consoles, films and TV, music, books and graphic novels, with covers,
  status, ratings, prices, loans and statistics. The library is a folder on the computer and needs no account.
  Hakobune is in pre-alpha.
Tags:
- books
- catalogue
- collection
- games
- movies
- music
ReleaseNotesUrl: https://github.com/typezangetsu/hakobune/releases/tag/v{hakobune}
''')
print("written: Hakobune", hakobune)

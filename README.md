# Packages

Install [Hakobune](https://github.com/typezangetsu/hakobune), the desktop app or the self-hosted server, with apt or pacman, and get
new versions with the system's updates.

## Ubuntu, Debian, Linux Mint, Pop!_OS

```sh
sudo curl -fsSLo /usr/share/keyrings/zangetsu.gpg https://pkgs.zangetsu.dev/zangetsu.gpg
echo "deb [arch=amd64 signed-by=/usr/share/keyrings/zangetsu.gpg] https://pkgs.zangetsu.dev/apt stable main" | sudo tee /etc/apt/sources.list.d/zangetsu.list
sudo apt update
sudo apt install hakobune          # the desktop app
sudo apt install hakobune-server   # the server
```

## Arch, CachyOS, EndeavourOS, Manjaro

```sh
curl -fsSLo /tmp/zangetsu.gpg https://pkgs.zangetsu.dev/zangetsu.gpg
sudo pacman-key --add /tmp/zangetsu.gpg
sudo pacman-key --lsign-key F00AB9969F66173E4ECDE153004942804D43B459
printf '\n[zangetsu]\nSigLevel = Required\nServer = https://pkgs.zangetsu.dev/arch/$arch\n' | sudo tee -a /etc/pacman.conf
sudo pacman -Syu hakobune          # the desktop app
sudo pacman -Syu hakobune-server   # the server
```

## The server after installing

```sh
sudo systemctl enable --now hakobune-server
```

Then open `http://<this computer's address>:8550`. The settings are in `/etc/hakobune-server.conf`, the library in
`/var/lib/hakobune-server`.
The first one to open it makes the first account and becomes the admin, so do that right away.

Before 0.19.0 the server was the package `hitsu`; `hakobune-server` replaces it. How to take the library along:
[Coming from Hitsu](https://github.com/typezangetsu/hakobune/blob/main/server/README.md#coming-from-hitsu).

## Good to know

The packages are the ones on [Hakobune's releases](https://github.com/typezangetsu/hakobune/releases), for 64-bit Intel and AMD
computers, signed with the key `F00A B996 9F66 173E 4ECD E153 0049 4280 4D43 B459`. `build.sh` makes both repositories from
those files; the `gh-pages` branch holds the result.

`listings.py` writes the AUR packages (`aur/`) and the winget entry (`winget/`) for a release; the "Check listings" workflow
installs them before they are sent.

# Packages

Install [Hakobune](https://github.com/typezangetsu/hakobune) and [Hitsu](https://github.com/typezangetsu/hitsu), its self-hosted server, with
apt or pacman, and get new versions with the system's updates.

## Ubuntu, Debian, Linux Mint, Pop!_OS

```sh
sudo curl -fsSLo /usr/share/keyrings/zangetsu.gpg https://pkgs.zangetsu.dev/zangetsu.gpg
echo "deb [arch=amd64 signed-by=/usr/share/keyrings/zangetsu.gpg] https://pkgs.zangetsu.dev/apt stable main" | sudo tee /etc/apt/sources.list.d/zangetsu.list
sudo apt update
sudo apt install hakobune   # the desktop app
sudo apt install hitsu      # the server
```

## Arch, CachyOS, EndeavourOS, Manjaro

```sh
curl -fsSLo /tmp/zangetsu.gpg https://pkgs.zangetsu.dev/zangetsu.gpg
sudo pacman-key --add /tmp/zangetsu.gpg
sudo pacman-key --lsign-key F00AB9969F66173E4ECDE153004942804D43B459
printf '\n[zangetsu]\nSigLevel = Required\nServer = https://pkgs.zangetsu.dev/arch/$arch\n' | sudo tee -a /etc/pacman.conf
sudo pacman -Syu hakobune   # the desktop app
sudo pacman -Syu hitsu      # the server
```

## Hitsu after installing

```sh
sudo systemctl enable --now hitsu
```

Then open `http://<this computer's address>:8550`. The settings are in `/etc/hitsu.conf`, the library in `/var/lib/hitsu`.
The first one to open it makes the first account and becomes the admin, so do that right away.

## Good to know

The packages are the ones on the releases of [Hakobune](https://github.com/typezangetsu/hakobune/releases) and [Hitsu](https://github.com/typezangetsu/hitsu/releases), for 64-bit Intel and AMD
computers, signed with the key `F00A B996 9F66 173E 4ECD E153 0049 4280 4D43 B459`. `build.sh` makes both repositories from
those files; the `gh-pages` branch holds the result.

`listings.py` writes the AUR packages (`aur/`) and the winget entry (`winget/`) for a release; the "Check listings" workflow
installs them before they are sent.

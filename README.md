# oriole-packages

Public apk repository for postmarketOS on the **Google Pixel 6** (`google-oriole`): the kernel, the device package,
our services and our forks of libcamera, mesa, NetworkManager, gst-plugins-base and qt6-qtsvg, built from
[pmaports-oriole](https://github.com/Rocho-EL-Locho/pmaports-oriole).

> [!IMPORTANT]
> Code and text in this repository were written largely with AI (Claude). Nura and postmarketOS
> [do not accept AI-generated contributions](https://docs.nura.eco/policies-and-processes/development/ai-policy.html):
> do not submit anything from here to them, not even in parts or rewritten, and do not ask them for help with it.
> This is not an official project of Nura, postmarketOS or Google. Issues and questions go to the
> [main project](https://github.com/Rocho-EL-Locho/pixel6-nura-postmarketos-unofficial/issues).

## Use

New to this? Start with the [installation guide](https://github.com/Rocho-EL-Locho/pixel6-nura-postmarketos-unofficial/blob/main/docs/install.md).

On a Pixel 6 that already runs postmarketOS edge (systemd edition), as root:

```sh
wget -O /etc/apk/keys/oriole-packages-8055f15a.rsa.pub https://rocho-el-locho.github.io/oriole-packages/oriole-packages-8055f15a.rsa.pub
echo "@oriole https://rocho-el-locho.github.io/oriole-packages" >> /etc/apk/repositories
apk update
```

Then install or update our packages with the `@oriole` tag (for example `apk add oriole-system@oriole`), so apk
never replaces them with the Alpine packages of the same name. The forks count too, for example
`apk add qt6-qtsvg@oriole` (without it, recent GNOME app icons show black squares in Plasma). For system upgrades use `oriole-upgrade` from
`oriole-system`: it upgrades carefully and puts a new kernel into the other A/B slot, with automatic fallback.

## What is not here

Google's files (firmware and the Android parts of the services: `firmware-google-oriole-*`, `oriole-*-android`)
must not be distributed. `device-google-oriole` depends on them; build them from the official
[factory image](https://developers.google.com/android/images) `CP3A.261005.002.A1` yourself with
[oriole-android-parts](https://github.com/Rocho-EL-Locho/oriole-android-parts). The
[main project](https://github.com/Rocho-EL-Locho/pixel6-nura-postmarketos-unofficial) explains which files each part
needs.

## Web page

`index.html` is only the page a browser shows at the repository address; apk does not use it.

## How it is made

The packages are built with pmbootstrap from the recipes in [pmaports-oriole](https://github.com/Rocho-EL-Locho/pmaports-oriole)
on the project's build machine, signed with the key above and published with `tools/publish-repo.py` from
pmaports-oriole; each publication replaces the older builds of the same packages. The sources and the history are in the
repositories of the single parts. Licenses: those of the packaged projects (see each package).

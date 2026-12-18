# oriole-packages

Public apk repository for postmarketOS on the **Google Pixel 6** (`google-oriole`): the kernel, the device package,
our services and our forks of libcamera, mesa, NetworkManager and gst-plugins-base, built from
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
never replaces them with the Alpine packages of the same name. For system upgrades use `oriole-upgrade` from
`oriole-system`: it upgrades carefully and puts a new kernel into the other A/B slot, with automatic fallback.

## What is not here

Google's files (firmware and the Android parts of the services: `firmware-google-oriole-*`, `oriole-*-android`)
must not be distributed. `device-google-oriole` depends on them; build them from the official
[factory image](https://developers.google.com/android/images) `CP3A.261005.002.A1` yourself (a tool for that is
planned). The [main project](https://github.com/Rocho-EL-Locho/pixel6-nura-postmarketos-unofficial) explains which
files each part needs.

## How it is made

The packages are built from the recipes in [pmaports-oriole](https://github.com/Rocho-EL-Locho/pmaports-oriole) by the
workflow `build packages` of this repository: pmbootstrap 3.13.0 on a GitHub arm64 runner, started by hand with the list
of packages. With `publish` it signs the new packages with the repository key, replaces the older builds of the same
packages, writes and signs the index (`tools/publish-repo.py` from pmaports-oriole) and commits the result. The sources
and the history are in the repositories of the single parts. Licenses: those of the packaged projects (see each package).

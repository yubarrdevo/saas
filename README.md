# Jellyfin for Samsung TVs

Install the Jellyfin client on a Samsung TV running Tizen, or use the TV browser to reach an existing Jellyfin server. The installer runs on a computer on the same local network as the TV.

[Português](README.pt-BR.md) · [Quick start](QUICK_START.md) · [Compare methods](COMPARISON.md) · [Instalação remota](INSTALACAO_REMOTA.md)

## Prepare the TV

1. Check that your TV runs Tizen and supports Developer Mode. On the Apps screen, enter `12345` and turn Developer Mode on.
2. Enter the computer’s IPv4 address on the TV network. If the computer has several network interfaces, check which one can reach the TV.
3. Restart the TV and find its own IPv4 address in the network settings. The script asks for this second address.

Samsung documents the [connection and developer settings](https://developer.samsung.com/smarttv/develop/getting-started/using-sdk/tv-device.html). The menus can vary by model.

## Install with Docker

Start Docker and run these commands in Bash on Linux or macOS.

```bash
git clone https://github.com/yuri-rod/saas.git
cd saas
./install-jellyfin.sh
```

The script pulls [Georift’s community image](https://github.com/Georift/install-jellyfin-tizen) on each run and passes the TV address as a positional argument. The container targets Linux AMD64. On Apple Silicon, enable AMD64 emulation in Docker.

## Install with the Tizen SDK

With Python 3.10 or newer, `sdb` and `tizen` installed, run `./install-no-docker.sh` from the checkout. The script downloads the standard `Jellyfin.wgt` from the [latest community release](https://github.com/jeppevinkel/jellyfin-tizen-builds/releases/latest). It checks the size and SHA-256 reported by GitHub, checks for the Tizen manifest and selects the connected TV by serial number.

The digest verifies the download against the published asset. The build comes from a community maintainer. For certificate requirements, manual commands or your own signed package, see [the SDK guide](MANUAL_INSTALL.md). Keep the helper files with the scripts.

## Connect to your server

Open Jellyfin from Apps on the TV. Enter your Jellyfin server address, for example `http://192.168.1.50:8096` on a trusted home network. A browser on the TV can also open that address if you prefer to try playback before installing the client.

## Troubleshooting

- **TV missing from the list.** Check the host IP in Developer Mode, restart the TV, and verify the computer and TV can reach each other. Guest Wi-Fi can isolate devices.
- **Package rejected.** Read the Tizen error before retrying. A different author certificate can prevent an update. Check the [package maintainer’s troubleshooting notes](https://github.com/jeppevinkel/jellyfin-tizen-builds) before removing an existing app.
- **Playback or sign-in trouble.** Check the server from another device on the same network. For client issues, see [Jellyfin Tizen](https://github.com/jellyfin/jellyfin-tizen) and the [Jellyfin forum](https://forum.jellyfin.org/).

## Tests

```bash
python3 -m unittest discover -s tests
shellcheck -x *.sh
```

The tests use simulated commands, GitHub responses and TV listings. They run offline and leave installed apps untouched.

## License

The installer toolkit uses the [MIT License](LICENSE). Jellyfin, the community builds and the container retain their own licenses.

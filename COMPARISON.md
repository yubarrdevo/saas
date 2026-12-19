# Choose how to use Jellyfin

| Method | What you need | What it does |
| --- | --- | --- |
| TV browser | A reachable Jellyfin server | Opens the server directly. Playback depends on the TV browser. |
| [Docker](QUICK_START.md) | Bash and Docker with Linux AMD64 support | Pulls Georift’s community image on every run. The container handles the package and Tizen tools. |
| [Tizen SDK helper](MANUAL_INSTALL.md) | Bash, Python 3.10 or newer, `sdb` and `tizen` | Retrieves the standard community build, verifies the digest and selects the specified TV. |
| [Manual SDK install](MANUAL_INSTALL.md#install-a-package-yourself) | Tizen SDK and a package you trust | Lets you select a specific version or use your own signed package. |
| [Remote help](INSTALACAO_REMOTA.md) | Authorized access to a computer on the TV network and someone with the remote control | Guides both people through the Docker or SDK method in Portuguese. |

All native installation methods require a compatible Tizen TV and Developer Mode. Use the computer’s address to configure Developer Mode, the TV’s address to install the app and the Jellyfin server’s address for playback.

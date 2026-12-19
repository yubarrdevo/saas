# Try Jellyfin on a Samsung TV

If your Jellyfin server is already running, open its address in the TV browser, for example `http://192.168.1.50:8096` on a home network. Use the address of the server you own.

## Install the Tizen client

Start Docker on a computer on the same network as the TV. Open a Bash terminal.

```bash
git clone https://github.com/yuri-rod/saas.git
cd saas
./install-jellyfin.sh
```

1. In Apps on the TV, enter `12345`. Enable Developer Mode and enter the computer’s local address. Check the suggested address if you use Ethernet, Wi-Fi and a VPN.
2. Restart the TV. Confirm that it is ready in the terminal.
3. Type the TV’s IPv4 address from its network settings. The script starts the [community installer](https://github.com/Georift/install-jellyfin-tizen).
4. Check the installed apps on the TV, open Jellyfin and enter the server address.

If you already have the Tizen SDK, [use the CLI installer](MANUAL_INSTALL.md). For a remote session over SSH, follow the [Portuguese guide](INSTALACAO_REMOTA.md).

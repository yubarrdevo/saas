# Jellyfin with the Samsung TV SDK

Use a computer on the TV’s local network. Install [Samsung’s TV SDK](https://developer.samsung.com/smarttv/develop/getting-started/setting-up-sdk/installing-tv-sdk.html) with its command line tools. The Bash helper needs Python 3.10 or newer and checks `PATH` and the default `~/tizen-studio` location.

## Use the helper

Open Apps on the TV, enter `12345`, enable Developer Mode, enter the IPv4 address of the computer and restart the TV. From the repository root, run the installer and enter the TV’s address when prompted.

```bash
./install-no-docker.sh
```

The helper selects exactly `Jellyfin.wgt` from [jeppevinkel’s latest release](https://github.com/jeppevinkel/jellyfin-tizen-builds/releases/latest). If GitHub omits the checksum, the download is incomplete or the package lacks `config.xml`, it stops before contacting the TV. The temporary package is removed after the command finishes or fails.

## Install a package yourself

Use this route if you have your own signed package, want a specific version or need to inspect the installation step by step. Put the package in a dedicated folder. For a community release, compare its SHA-256 to the digest on the release page.

```bash
export PATH="$HOME/tizen-studio/tools:$HOME/tizen-studio/tools/ide/bin:$PATH"
cd "$HOME/Downloads"
shasum -a 256 Jellyfin.wgt
sdb connect 192.168.1.40:26101
sdb devices
```

Replace the example address with the TV’s IPv4 address. Find its serial in the first column and check the second column says `device`. Run the command from the folder containing the package. If the filename differs, change the argument to `-n`.

```bash
tizen install -s 192.168.1.40:26101 -n Jellyfin.wgt -- "$PWD"
```

On Windows, use the corresponding `sdb.exe` and `tizen.bat` tools and supply the full package directory after `--`. Samsung documents both [serial and target selection](https://developer.samsung.com/smarttv/develop/getting-started/using-sdk/command-line-interface.html).

## If installation fails

- If the device is offline, check the computer IP in Developer Mode and restart the TV before reconnecting.
- If Tizen reports an author certificate mismatch, check the signing profile used for the installed version. Removing the app may erase local settings. The script leaves that choice to you.
- For signing requirements, follow [Samsung’s certificate guide](https://developer.samsung.com/smarttv/develop/getting-started/setting-up-sdk/creating-certificates.html). Keep signing keys, passwords and certificates outside the repository.
- If your router assigns a different IP to the TV after a restart, check its address again and select the updated serial.
- If your shell reports a permission error for the helper, run `bash install-no-docker.sh` from the checkout. Check that the SDK executables belong to a working SDK installation.
- After installing, open Apps on the TV, launch Jellyfin and sign in to your own server.

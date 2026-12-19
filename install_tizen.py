import hashlib
import ipaddress
import json
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

REPOSITORY = "jeppevinkel/jellyfin-tizen-builds"
PACKAGE = "Jellyfin.wgt"


def sdk_tool(name, relative_path):
    path = shutil.which(name) or shutil.which(
        str(Path.home() / "tizen-studio" / relative_path)
    )
    if not path:
        raise RuntimeError(f"Add {name} from the Tizen SDK to PATH.")
    return path


def download_package(directory):
    with urllib.request.urlopen(
        f"https://api.github.com/repos/{REPOSITORY}/releases/latest", timeout=30
    ) as response:
        release = json.load(response)
    asset = next((a for a in release["assets"] if a["name"] == PACKAGE), None)
    if not asset:
        raise RuntimeError(f"Release has no {PACKAGE}.")
    url = f"https://github.com/{REPOSITORY}/releases/download/{release['tag_name']}/{PACKAGE}"
    if asset["browser_download_url"] != url or not asset.get("digest"):
        raise RuntimeError("Release asset URL or digest is missing or unexpected.")

    path = directory / PACKAGE
    digest = hashlib.sha256()
    with urllib.request.urlopen(url, timeout=60) as response, path.open("xb") as output:
        while chunk := response.read(65536):
            digest.update(chunk)
            output.write(chunk)
    if (
        path.stat().st_size != asset["size"]
        or asset["digest"] != f"sha256:{digest.hexdigest()}"
    ):
        raise RuntimeError("Jellyfin.wgt failed the size or SHA-256 check.")
    with zipfile.ZipFile(path) as archive:
        if "config.xml" not in archive.namelist():
            raise RuntimeError("The downloaded package has no config.xml.")
    print(
        f"Verified {PACKAGE} from {release['tag_name']} (SHA-256 {digest.hexdigest()}).",
        flush=True,
    )


def install(address):
    sdb = sdk_tool("sdb", "tools/sdb")
    tizen = sdk_tool("tizen", "tools/ide/bin/tizen")
    serial = f"{ipaddress.IPv4Address(address)}:26101"
    with tempfile.TemporaryDirectory() as folder:
        download_package(Path(folder))
        subprocess.run([sdb, "connect", serial], check=True, timeout=30)
        devices = subprocess.check_output([sdb, "devices"], text=True, timeout=15)
        if not any(
            line.split()[:2] == [serial, "device"] for line in devices.splitlines()
        ):
            raise RuntimeError(
                f"{serial} is not connected. Check Developer Mode and the host computer IP."
            )
        subprocess.run(
            [tizen, "install", "-s", serial, "-n", PACKAGE, "--", folder], check=True
        )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 install_tizen.py TV_IPV4")
    try:
        install(sys.argv[1])
    except (
        OSError,
        ValueError,
        KeyError,
        RuntimeError,
        subprocess.SubprocessError,
        zipfile.BadZipFile,
    ) as exc:
        sys.exit(f"Installation stopped. {exc}")

import hashlib
import io
import json
import os
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import install_tizen as installer

ROOT = Path(__file__).resolve().parents[1]
TV = "192.0.2.18"


class ScriptTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.args = self.folder / "args"
        self.env = dict(
            os.environ, PATH=f"{self.folder}:/usr/bin:/bin", ARGS_FILE=str(self.args)
        )
        self.mock_tool("docker")
        self.mock_tool("python3")

    def mock_tool(self, name):
        tool = self.folder / name
        tool.write_text(
            '#!/bin/sh\nprintf "%s\\n" "$@" > "$ARGS_FILE"\nexit "${TOOL_STATUS:-0}"\n'
        )
        tool.chmod(0o700)

    def run_script(self, name, answers):
        return subprocess.run(
            ["bash", ROOT / name],
            cwd=self.folder,
            env=self.env,
            text=True,
            input=answers,
            capture_output=True,
            timeout=5,
            check=False,
        )

    def test_docker_gets_positional_address(self):
        result = self.run_script("install-jellyfin.sh", f"yes\n{TV}\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            self.args.read_text().splitlines(),
            [
                "run",
                "--rm",
                "--pull=always",
                "--platform",
                "linux/amd64",
                "ghcr.io/georift/install-jellyfin-tizen:latest",
                TV,
            ],
        )

    def test_both_sdk_entry_points(self):
        for name, answers in [
            ("install-no-docker.sh", f"yes\n{TV}\n"),
            ("instalacao-remota.sh", f"2\ns\n{TV}\ns\n\n"),
        ]:
            with self.subTest(name=name):
                result = self.run_script(name, answers)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    self.args.read_text().splitlines(), ["./install_tizen.py", TV]
                )
                self.args.unlink()

    def test_reject_invalid_address(self):
        for address in [
            "",
            "10.0.0.256",
            "10.0.0.04",
            "localhost",
            "--help",
            "10.0.0.1 10.0.0.2",
        ]:
            with self.subTest(address=address):
                result = self.run_script("install-jellyfin.sh", f"yes\n{address}\n")
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(self.args.exists())

    def test_cancel_without_running_installer(self):
        self.assertEqual(self.run_script("install-jellyfin.sh", "no\n").returncode, 0)
        self.assertFalse(self.args.exists())

    def test_remote_failure_is_reported(self):
        self.env["TOOL_STATUS"] = "7"
        result = self.run_script("instalacao-remota.sh", f"1\ns\n{TV}\n")
        self.assertEqual(result.returncode, 7)
        self.assertEqual(self.args.read_text().splitlines()[-1], TV)


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.archive = io.BytesIO()
        with zipfile.ZipFile(self.archive, "w") as zipped:
            zipped.writestr("config.xml", "<widget/>")
        data = self.archive.getvalue()
        self.archive.seek(0)
        self.asset = {
            "name": "Jellyfin.wgt",
            "size": len(data),
            "browser_download_url": f"https://github.com/{installer.REPOSITORY}/releases/download/v1/Jellyfin.wgt",
            "digest": "sha256:" + hashlib.sha256(data).hexdigest(),
        }

    def release(self):
        return io.BytesIO(
            json.dumps({"tag_name": "v1", "assets": [self.asset]}).encode()
        )

    def test_integrity_failure_stops_installation(self):
        self.asset["digest"] = "sha256:" + "0" * 64
        with (
            tempfile.TemporaryDirectory() as folder,
            patch("urllib.request.urlopen", side_effect=[self.release(), self.archive]),
            self.assertRaisesRegex(RuntimeError, "SHA-256"),
        ):
            installer.download_package(Path(folder))

    def test_unexpected_download_url(self):
        self.asset["browser_download_url"] = "https://example.org/Jellyfin.wgt"
        with (
            tempfile.TemporaryDirectory() as folder,
            patch("urllib.request.urlopen", return_value=self.release()) as fetch,
            self.assertRaises(RuntimeError),
        ):
            installer.download_package(Path(folder))
        fetch.assert_called_once()

    def test_only_selected_serial_receives_the_package(self):
        serial = f"{TV}:26101"
        devices = f"192.0.2.1:26101 device Other\n{serial} device Target\n"
        with (
            patch("shutil.which", side_effect=["sdb", "tizen"]),
            patch("urllib.request.urlopen", side_effect=[self.release(), self.archive]),
            patch("subprocess.check_output", return_value=devices),
            patch("subprocess.run") as run,
        ):
            installer.install(TV)
        self.assertEqual(run.call_args_list[0].args[0], ["sdb", "connect", serial])
        args = run.call_args.args[0]
        self.assertEqual(
            args[:-1], ["tizen", "install", "-s", serial, "-n", "Jellyfin.wgt", "--"]
        )
        self.assertFalse(Path(args[-1]).exists())

    def test_offline_target_does_not_fall_back_to_another_tv(self):
        devices = f"{TV}:26101 offline Target\n192.0.2.1:26101 device Other"
        with (
            patch("shutil.which", side_effect=["sdb", "tizen"]),
            patch("urllib.request.urlopen", side_effect=[self.release(), self.archive]),
            patch("subprocess.check_output", return_value=devices),
            patch("subprocess.run") as run,
            self.assertRaisesRegex(RuntimeError, "not connected"),
        ):
            installer.install(TV)
        run.assert_called_once()

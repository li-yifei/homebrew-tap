"""Check the pinned LG TV Control release without installing or running it."""

import hashlib
import plistlib
import re
import sys
import zipfile
from pathlib import Path


def check(archive):
    cask = (Path(__file__).resolve().parents[1] / "Casks/lgtv-control.rb").read_text()

    def field(name):
        match = re.search(r'^  ' + re.escape(name) + r' "([^"]+)"', cask, re.MULTILINE)
        if not match:
            raise ValueError(f"Missing cask field {name}")
        return match[1]

    if hashlib.sha256(archive.read_bytes()).hexdigest() != field("sha256"):
        raise ValueError("Archive SHA-256 does not match the cask")
    with zipfile.ZipFile(archive) as bundle:
        contents = field("app") + "/Contents"
        info = plistlib.loads(bundle.read(contents + "/Info.plist"))
        if info["CFBundleShortVersionString"] != field("version"):
            raise ValueError("App version does not match the cask")
        if info["CFBundleIdentifier"] != field("uninstall quit:"):
            raise ValueError("Bundle identifier does not match the uninstall target")
        binary = contents + "/MacOS/" + info["CFBundleExecutable"]
        if field("binary") != "#{appdir}/" + binary:
            raise ValueError("CLI symlink does not point to the app executable")
        if not (bundle.getinfo(binary).external_attr >> 16) & 0o111:
            raise ValueError("The app executable has no execute permission")
    print(f"Verified {field('app')} {field('version')} and its CLI target")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 scripts/check-release.py LG-TV-Control.app.zip")
    try:
        check(Path(sys.argv[1]))
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, plistlib.InvalidFileException) as error:
        sys.exit(str(error))

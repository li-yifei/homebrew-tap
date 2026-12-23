# li-yifei/homebrew-tap

## LG TV Control

[LG TV Control](https://github.com/li-yifei/lgtv-control-menubar) installs a menu bar app and the `lgtv` command on Apple Silicon Macs running macOS 14 Sonoma or later.

The app is self-signed. The cask removes the app's quarantine attribute during installation. Review the [cask](Casks/lgtv-control.rb) before installing.

```sh
brew install --cask li-yifei/tap/lgtv-control
lgtv --version
```

Launch **LG TV Control** and choose **Pair / Re-pair** from the menu bar. Enter the TV's address and accept the pairing prompt on the TV. Run `lgtv status --json` to check the connection. See the [app guide](https://github.com/li-yifei/lgtv-control-menubar#local-connection) for standby and network troubleshooting.

### Upgrade or remove

Quit the app before upgrading.

```sh
brew update
brew upgrade --cask lgtv-control
```

Run `brew uninstall --cask lgtv-control` to remove the app and CLI. Adding `--zap` also removes the default `~/.config/lgtv-pairing.json` file. The cask leaves custom configuration paths and Keychain entries untouched.

### Check a release before updating the tap

After editing the version and checksum, download the corresponding ZIP from [GitHub Releases](https://github.com/li-yifei/lgtv-control-menubar/releases) and run this check from the tap checkout.

```sh
python3 scripts/check-release.py /path/to/LG-TV-Control.app.zip
```

The checker verifies the file checksum, app version, bundle identifier and executable path and permissions without installing or launching the app. It uses only Python 3's standard library.

cask "lgtv-control" do
  version "0.6.0"
  sha256 "50f05da8e5fc9b06aa0a6f16f035b730b3e36e3dc398933c23b76b0bd5298033"

  url "https://github.com/li-yifei/lgtv-control-menubar/releases/download/v#{version}/LG-TV-Control.app.zip"
  name "LG TV Control"
  desc "Menu bar app and CLI for controlling an LG webOS TV"
  homepage "https://github.com/li-yifei/lgtv-control-menubar"

  depends_on arch: :arm64
  depends_on macos: :sonoma

  app "LG TV Control.app"
  binary "#{appdir}/LG TV Control.app/Contents/MacOS/LGTVControl", target: "lgtv"

  postflight do
    system_command "/usr/bin/xattr",
                   args: ["-dr", "com.apple.quarantine", "#{appdir}/LG TV Control.app"],
                   sudo: false
  end

  uninstall quit: "io.github.li-yifei.lgtv-control"

  zap trash: [
    "~/.config/lgtv-pairing.json",
  ]
end

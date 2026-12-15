# ☀️ Light / Dark 🌙

**A comfortable light or dark appearance, with a choice that stays on your device.**

[🇫🇷 Lire en français](README.fr.md) · [📦 Download](https://github.com/YGomiero/colormode/releases/tag/1.0.4) · [💬 Support](https://github.com/YGomiero/colormode/issues)

[![Version](https://img.shields.io/badge/version-1.0.4-315fa8)](https://github.com/YGomiero/colormode/releases/tag/1.0.4)
[![License](https://img.shields.io/badge/license-GPL--2.0--or--later-23835d)](LICENSE.txt)
![Joomla](https://img.shields.io/badge/tested-Joomla_6.2.2-485f92)
![Languages](https://img.shields.io/badge/languages-EN_%7C_FR-7962a5)
[![Support](https://img.shields.io/badge/support-GitHub_Issues-394558)](https://github.com/YGomiero/colormode/issues)

![Light / Dark — light and dark website illustration](assets/light-dark-banner.svg)

A free Joomla system plugin and optional site module by **Yann Gomiero**. Cassiopeia support is enabled by default. No account, external runtime service or subscription is required.

## ✨ Make the theme your own

- ☀️ **Light, dark or automatic:** follow the device preference or choose manually.
- 🧩 **Place it where it belongs:** a native Joomla module, a floating button, or an automatic fallback without a duplicate control.
- 🎨 **Customize the details:** three icon families, custom images, shapes, sizes and color palettes.
- 🖼️ **Adapt your logo:** select light/dark variants through Joomla’s media manager.
- 🧭 **Respect visitor choices:** keyboard controls, visible focus, reduced motion and targets at least 44 pixels wide.
- 🔒 **Keep preferences local:** optional browser storage, 180 days by default, with no tracking.
- 🔄 **Stay current:** Joomla’s native updater uses the public GitHub update feed.

## 🚀 Install

1. Download **pkg_colormode-1.0.4.zip** from [Releases](https://github.com/YGomiero/colormode/releases/tag/1.0.4), not GitHub’s source archive.
2. Install it through **System → Install → Extensions**.
3. Enable **System - Light / Dark** in Plugins, with Public access.
4. Optionally publish a **Light / Dark** site module in a template position and assign its menu pages.

In the plugin’s **Button and icons** tab, choose Automatic, Module only or Floating control only. Colors and icons are shared across modules. Your existing light template colors are preserved by default.

## Uninstall

In **System → Manage → Extensions**, the plugin and module can be uninstalled individually. Uninstall the **Light / Dark** package to remove both. Without the plugin, a remaining module displays no switch. Updating or reinstalling the package installs both extensions again. Uninstalling the plugin removes its settings; an ordinary upgrade preserves them.

## 📚 Documentation and compatibility

[English guide](docs/README.en.md) · [French guide](docs/README.fr.md) · [Developer notes](docs/ARCHITECTURE.md) · [Validation](docs/VALIDATION.md)

Runtime verified on **Joomla 6.2.2, PHP 8.3.30 and Cassiopeia**. The code includes a Joomla 5.4 constructor path, but Joomla 5.4 has not been runtime-tested. Custom templates and extensions may need additional CSS integration; this is not a universal color converter. It does not theme the administrator interface.

## 💬 Support and contributions

[Report a bug](https://github.com/YGomiero/colormode/issues/new?template=bug.yml) or [suggest an improvement](https://github.com/YGomiero/colormode/issues/new?template=feature.yml). English and French are welcome. Include Joomla/PHP versions, your template and steps to reproduce. Never post credentials or personal visitor data. See [SUPPORT.md](SUPPORT.md).

Free and open source under [GPL version 2 or later](LICENSE.txt). Joomla is a trademark of Open Source Matters, Inc. This project is independent and is not affiliated with or endorsed by the Joomla project.

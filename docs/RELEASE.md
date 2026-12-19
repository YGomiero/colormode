# ColorMode 1.0.6

- Fix unreadable text and links in Convert Forms front-end submission lists when alternating rows retain a light background in dark mode.
- Apply matching dark backgrounds, text and borders to list and detail table cells; preserve alternating rows, status badges and action-button colors.
- Leave the original light appearance and template-only palettes unchanged.
- Refresh versioned assets after upgrading.

Install **pkg_colormode-1.0.6.zip** over the previous version, or use Joomla's native extension updater. Existing settings are preserved.

---

# ColorMode 1.0.5

- Use ColorMode consistently as the installed extension name in English and French. Light / Dark remains a description of its functionality.
- Align the package, plugin, module and documentation with the JED listing name.
- Preserve extension identifiers, settings and the native update path; no migration is required.

Install **pkg_colormode-1.0.5.zip** over the previous version, or use Joomla's native extension updater.

---

# Light / Dark 1.0.4

- Fix unreadable Joomla system messages in dark mode, including the logout confirmation.
- Apply matching dark surfaces and readable text to success, information, warning and error alerts. Preserve semantic icon strips and native dismissal.
- Keep the original light appearance and template-managed palettes unchanged.
- Bump asset versions so browsers load the corrected stylesheet after upgrading.

Install **pkg_colormode-1.0.4.zip** over the previous version, or use Joomla's native extension updater. Existing settings are preserved. Tested on Joomla 6.2.2 with Cassiopeia and Cassiopeia Extended.

---

# Light / Dark 1.0.3

- Keep entered text readable in dark mode when Convert Forms field styles override inherited colors.
- Limit this compatibility fallback to the active plugin dark palette; light mode, template-only mode, placeholders and buttons retain their existing behavior.

Install **pkg_colormode-1.0.3.zip** over the previous version. The equivalent CSS workaround was confirmed by a user with Convert Forms 5.2.7 Pro. That exact Pro version was not installed in our test environment; local regression checks use Convert Forms 6.0.0-RC24 Free.

After updating, the temporary Convert Forms text-color workaround can be removed from your template's `user.css` when using the plugin palette. Clear cached assets and check the form again.

---

# Light / Dark 1.0.2

- Fix unreadable Convert Forms labels and choices when dark mode is enabled.
- Adapt form backgrounds, entered text, placeholders and input borders through Convert Forms color variables.
- Preserve the original light appearance unless the optional light palette is enabled.

Install **pkg_colormode-1.0.2.zip** over the previous version. The fix is automatic when the plugin palette is active. Tested locally with Cassiopeia, Joomla 6.2.2 and Convert Forms 6.0.0-RC24 Free (a prerelease).

---

# Light / Dark 1.0.1

- Fix: allow the system plugin and site module to be uninstalled individually through Joomla.
- Removing the complete package remains available. A module left without its plugin stays inactive.
- Clarify removal and reinstallation behavior in English and French documentation.

Install **pkg_colormode-1.0.1.zip** over version 1.0.0 before trying individual removal. An upgrade preserves settings; uninstalling the plugin removes its settings. Package updates and reinstalls install both extensions again.

---

# Light / Dark 1.0.0

☀️ First public release of a free light/dark theme switch for Joomla, by Yann Gomiero.

- 🌙 Light, dark and automatic device preference.
- 🧩 System plugin plus native site module; automatic placement prevents floating duplicates.
- 🎨 Cassiopeia support, configurable colors, icons and local logo variants.
- 🔒 Local preference storage with configurable expiry and no tracking.
- 🌍 English/French interface and illustrated documentation.
- 🔄 Native Joomla update feed and GitHub Issues support.

Install **pkg_colormode-1.0.0.zip**, then enable the system plugin. Runtime tested on Joomla 6.2.2 / PHP 8.3.30 / Cassiopeia. Joomla 5.4 runtime and arbitrary third-party templates are not validated.

JED submission is a separate review process; this release does not imply JED approval.

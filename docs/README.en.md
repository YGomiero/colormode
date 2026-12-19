# ColorMode — 1.0.6

GPL-2.0-or-later Joomla extension by Yann Gomiero. Includes a system plugin and optional site module. No sample content, accounts, remote services or forum dependency.

Install pkg_colormode-1.0.6.zip through Joomla Extensions Installer. Enable **System — ColorMode**, with Public access. Cassiopeia support is enabled by default; original light colors are preserved.

## Module placement

Create a **ColorMode** site module, select a template position, publish it and assign menu pages. Hide the title if desired. Left, center and right alignment are available. Cassiopeia’s `menu` position places it in the header.

In the plugin’s **Button and icons** tab, choose Automatic (module when present, floating control otherwise), Module only (no control without a published module) or Floating control only. Multiple modules remain synchronized. Joomla controls module access, publication dates and menu assignments. Icons and colors are shared plugin settings.

## Settings

Initial light, dark or system mode; optional local preference memory (180 days by default); three icon families or custom local media; optional label, button size and shape; configurable color palettes. The monitor button restores system mode.

The **Light-mode logo** and **Dark-mode logo** fields open Joomla’s media manager. Cassiopeia logo detection is automatic. Advanced targeting accepts a simple class or ID of the image element. Empty fields preserve the original image. Local images/ and media/ PNG, JPG, WebP and SVG files only; picture sources are not supported.

Extra custom surfaces can be targeted by simple CSS classes or IDs. Template-only mode delegates colors to the template and exposes data-colormode, data-theme and data-bs-theme. Disable competing theme controls.

## Privacy and compatibility

Preference stays in browser local storage, scoped by site and base path. No cookies, tracking or network requests. Expiry is checked on load; browsers may clear data earlier. Storage failures do not prevent switching. Keyboard focus, labeled buttons, minimum 44px targets, reduced-motion and print support.

Intended for Joomla 5.4/6, PHP 8.1 minimum subject to Joomla requirements. Runtime tested on **Joomla 6.2.2 / PHP 8.3.30 / Cassiopeia** only. Highly customized templates and components may require additional styling. Administrator and tmpl=component views are excluded.

Uninstall the package to remove both extensions. Existing local preferences expire normally. Updates are delivered through Joomla’s native updater using the public GitHub feed. Manual package downloads remain available.

## Individual removal

The plugin and module can be uninstalled independently in **System → Manage → Extensions**. A remaining module stays inactive without the plugin. Remove the package to uninstall the remaining extensions. Updating or reinstalling the package installs both extensions again. Uninstalling the plugin deletes its settings; upgrading preserves them.

## Convert Forms

Convert Forms follows the active palette for backgrounds, labels, choices, entered text and borders. Original light styles are preserved unless the optional light palette is enabled. Tested with Convert Forms 6.0.0-RC24 Free, a prerelease, on Cassiopeia. Neither Convert Forms nor demonstration content is bundled in this package. Explicit colors on custom elements may still need adaptation.

Version 1.0.3 also enforces entered-text contrast in dark mode when field-level colors override inherited values. This fallback requires the plugin palette; template-only mode is unchanged. The equivalent workaround was confirmed by a Convert Forms 5.2.7 Pro user.

## Convert Forms submission lists

In dark palette mode, submission tables keep readable text, links and alternating dark rows. Detail-table cells and borders are adapted too. Status badges and action buttons retain their own colors. Light mode and template-only palettes are unchanged.

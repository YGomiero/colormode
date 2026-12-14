# Developer notes

## Rendering contract

The system plugin owns settings, palette and preference logic. onBeforeCompileHead validates settings and registers a small synchronous bootstrap before the main script; this prevents a saved dark preference from waiting for DOMContentLoaded. Joomla’s Web Asset Manager owns asset output, including CSP-related handling.

The site module emits a typed HTML comment containing its integer ID and an allowlisted alignment. onAfterRender replaces only markers actually present in the rendered response. Joomla has already applied module access, menu assignments and publication dates. Automatic mode suppresses the floating fallback only when a marker was rendered. Module-only mode still loads the theme even on pages with no control.

Markers and controls contain no visitor preference. The browser resolves its local preference independently, so shared page HTML does not encode one user’s theme. HTML minifiers must preserve the module marker until this plugin’s onAfterRender handler has run.

## Browser state

The state is light, dark or auto; effective theme is derived from matchMedia only in auto. Explicit choices renew expiry. Page reads do not extend it. Storage errors fall back to the configured default. Storage events synchronize tabs; pageshow handles back/forward cache restores. Multiple modules are updated from the same state.

Logos are replaced only after DOM readiness. A WeakMap preserves original src/srcset values; custom variants remove srcset to prevent a responsive candidate overriding the chosen image. Empty variants restore the original template image.

## Input boundaries

Settings restrict colors to six-digit hex, numeric dimensions to bounded ranges, custom targets to simple class/ID selectors, and media to local images/ or media/ paths. Administrator-supplied SVG is loaded as an img, never injected inline. Built-in SVG is trusted source code. Output attributes are HTML-escaped. No content or template files are rewritten.

## Build and update

Run `python build-manifest.py`, then `python build.py`. The package contains plugin and module; its manifest alone owns the update feed to keep their versions aligned. Publish the exact package ZIP and SHA256SUMS as release assets, then make the generated updates.xml available on main. Do not silently replace published release assets; increment the version for subsequent releases.

The optional forum adapter uses existing component CSS hooks internally. Product-facing settings deliberately use the generic word “forum”. The module depends on the system plugin being enabled; both ship in one package.

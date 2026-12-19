# Validation

## Version 1.0.6 — Convert Forms submission tables

- Reproduced on a native Convert Forms 6.0.0-RC24 Free submissions menu on pc.test, Joomla 6.2.2/Cassiopeia, using four isolated fictitious submissions. No third-party source files were changed.
- Before: pale text rgb(225, 232, 244) over hard-coded rgb(243, 243, 243) alternating rows. After: alternating rgb(25, 39, 58) and rgb(17, 27, 43), with matching dark borders.
- Computed light-mode cell, link and badge colors match the pre-fix baseline exactly. Status badge colors remain unchanged in dark mode.
- Pagination opens page 2; the View action opens a native detail page whose 22 cells have matching dark backgrounds and readable text.
- Local fixture content, forms and menu items are not included in the package. Robert’s exact remote installation was not accessed or changed.


## Version 1.0.5 — ColorMode naming

- Native upgrade on pc.test succeeded without installer messages.
- 6 portable input-boundary checks and 32 local rendering/settings checks passed.
- JavaScript syntax validated. JED Checker 3.4.0: 0 errors, 0 warnings, 13 existing notices (optional manifest metadata and language discovery in nested archives).
- Extension identifiers and configuration keys are unchanged.

# Validation — 15 December 2026

## Version 1.0.4 — Joomla system alert contrast

- Reproduced the reported logout message on pc.test: rgb(225, 232, 244) text over a white alert background with the dark palette active.
- Verified native Joomla-rendered success, information, warning and error alerts on both installed Cassiopeia and Cassiopeia Extended templates.
- Corrected dark alerts use rgb(225, 232, 244) text and close controls over rgb(25, 39, 58). Semantic colored icon strips remain intact; closing an alert removes it normally.
- Light-mode colors match the pre-fix baseline: rgb(34, 38, 42) text over white. The rule only applies to the active plugin dark palette.
- Native package upgrade to 1.0.4 succeeded on pc.test with no installer messages. Browser asset URLs use version 1.0.4.
- All 6 portable settings and 32 local renderer/input checks pass. JavaScript syntax passes. JED Checker: 0 errors, 0 warnings, 13 existing notices. No JED submission.

## Version 1.0.3 — entered-text compatibility fallback

- A forum user confirmed that the targeted dark-mode text-color workaround fixes their Convert Forms 5.2.7 Pro form. This is user-reported validation, not a local installation of that exact Pro version.
- Browser checks on pc.test with Convert Forms 6.0.0-RC24 Free verify readable entered text in input and textarea fields (rgb(225, 232, 244) over rgb(17, 27, 43)).
- Isolated browser fixtures with explicit field colors verify input, textarea and select overrides only with the dark plugin palette active. Submit-button colors, light-mode colors and template-only dark-mode colors remain unchanged.
- JED Checker 3.4.0: 0 errors, 0 warnings, 13 notices (existing baseline). All 6 portable settings and 32 local renderer/input checks pass; JavaScript syntax passes.

## Version 1.0.2 — Convert Forms contrast

- Tested on Joomla 6.2.2, PHP 8.3.30 and Cassiopeia with Convert Forms 6.0.0-RC24 Free (an upstream prerelease).
- Reproduced dark-mode labels and radio choices retaining #333 over a dark page background. The active ColorMode palette now supplies the form's native color variables.
- Browser verification: labels and choices use rgb(225, 232, 244) over rgb(25, 39, 58); text fields use rgb(225, 232, 244) over rgb(17, 27, 43).
- With the normal light palette inactive, computed label, choice and background colors match the values recorded before the fix.
- A two-step form was completed and submitted successfully in dark mode, reaching its confirmation page. The example uses fictitious data and no email task.
- Convert Forms and the local article, menu and submission data are not included in the ColorMode package.
- JED Checker 3.4.0: 0 errors, 0 warnings, 13 notices (same documented baseline). All 6 portable settings checks and 32 local renderer/input checks pass, as do PHP and JavaScript syntax checks.

## Version 1.0.1 — independent plugin removal

- Native Joomla upgrade from 1.0.0 to 1.0.1 completed on pc.test; an additional upgrade preserved plugin settings.
- Actual individual plugin uninstall succeeded without messages or errors; plugin files and registration were removed.
- Published module instances and their configuration remained unchanged. The public homepage returned HTTP 200 without theme controls or plugin assets while the plugin was absent.
- Package reinstallation succeeded; the local test configuration was restored explicitly from backup (uninstalling normally removes plugin settings).

- Version 1.0.1: JED Checker 3.4.0 reports 0 errors, 0 warnings and 13 notices, matching the initial baseline below. The 6 portable settings checks and 32 local renderer/input checks pass.

## Initial 1.0.0 validation

Runtime environment: Joomla 6.2.2, PHP 8.3.30, Cassiopeia. This is the verified platform, not a claim that every template or Joomla version has been tested.

- Native Joomla installation and package upgrade preserve existing plugin settings.
- French administrator parameters and native media selection verified in the browser.
- Module publication, unpublication and menu placement verified; automatic floating fallback does not duplicate the module.
- Light/dark switching and preference persistence verified across reloads and navigation.
- Responsive rendering checked at a 390px iframe width, in light and dark modes. No physical-phone test is claimed.
- 32 PHP input-boundary and module-rendering checks passed; PHP lint and JavaScript syntax checks passed.
- JED Checker **3.4.0**: **0 errors, 0 warnings, 13 notices**. Update-server declaration, PHP guards, syntax, security and encoding checks pass.

Notices concern optional manifest metadata, the absence of a package language file, and language-key discovery in nested plugin archives. The nine flagged runtime keys are present in both bundled language files and render correctly in browser testing. These notices are retained in the test record, not hidden by modifying the checker.

Joomla 5.4 runtime, arbitrary third-party templates and physical devices were not validated. JED submission/approval is separate from local checker results.

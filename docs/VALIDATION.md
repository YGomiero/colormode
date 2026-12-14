# Validation — 14 December 2026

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

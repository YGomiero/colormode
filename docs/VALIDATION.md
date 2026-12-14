# Validation — 14 December 2026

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

<?php
/** Input-boundary smoke checks; run with php tests/settings.php. */
define('_JEXEC', 1);
require __DIR__ . '/../plugin/src/Support/Settings.php';
use Joomla\Plugin\System\Colormode\Support\Settings;
$checks = [
    'remote media rejected' => Settings::image('https://example.com/a.png', '/') === '',
    'path traversal rejected' => Settings::image('images/../a.png', '/') === '',
    'media metadata accepted' => Settings::image('images/logo.png#joomlaImage://local-images/logo.png', '/') === '/images/logo.png',
    'CSS injection rejected' => Settings::color('red;}body{display:none', '#ffffff') === '#ffffff',
    'simple selectors only' => Settings::selectors(".banner\n#brand\nbody *") === ['.banner', '#brand'],
    'size bounded' => Settings::number(9999, 44, 64, 46) === 64,
];
foreach ($checks as $name => $passed) {
    if (!$passed) throw new RuntimeException($name);
}
echo count($checks) . " checks passed\n";

<?php
/**
 * Light / Dark for Joomla.
 *
 * @package    ColorMode
 * @copyright  Copyright (C) 2026 Yann Gomiero
 * @license    GNU General Public License version 2 or later; see LICENSE.txt
 */
namespace Joomla\Plugin\System\Colormode\Support;

defined('_JEXEC') or die;

/** Small allow-lists keep backend settings safe in CSS, URLs and HTML attributes. */
final class Settings
{
    /** Treat stored administrator settings as input, including stale values after upgrades. */
    public static function choice(mixed $value, array $allowed, string $fallback): string
    {
        return is_string($value) && in_array($value, $allowed, true) ? $value : $fallback;
    }

    /** Restrict interpolated CSS values to opaque six-digit colors. */
    public static function color(mixed $value, string $fallback): string
    {
        return is_string($value) && preg_match('/^#[a-f0-9]{6}$/iD', $value) ? $value : $fallback;
    }

    /** Bound layout and retention settings even when saved outside the form. */
    public static function number(mixed $value, int $min, int $max, int $fallback): int
    {
        return is_numeric($value) ? max($min, min($max, (int) $value)) : $fallback;
    }

    /**
     * Resolve Joomla media paths without introducing third-party image requests.
     * The browser handles SVG as an image, never as inline executable markup.
     * An empty result deliberately selects the original logo or built-in icon.
     */
    public static function image(mixed $value, string $root): string
    {
        // Joomla's media field may append #joomlaImage metadata. Never allow remote URLs.
        $path = explode('#', (string) $value, 2)[0];
        if (!preg_match('~^(?:images|media)/[a-z0-9_ /().-]+\.(?:png|jpe?g|webp|svg)$~iD', $path)
            || str_contains($path, '..')) {
            return '';
        }
        return $root . implode('/', array_map('rawurlencode', explode('/', $path)));
    }

    /** Extra integration targets deliberately accept only class and ID selectors. */
    public static function selectors(mixed $value): array
    {
        $items = preg_split('/[\r\n,]+/', (string) $value) ?: [];
        return array_values(array_filter(array_map('trim', $items), static fn ($s) =>
            (bool) preg_match('/^[.#][a-zA-Z_][a-zA-Z0-9_-]*$/D', $s)));
    }

    /** Return trusted, dependency-free artwork; never interpolate administrator markup. */
    public static function svg(string $family, string $kind): string
    {
        $sun = '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M4.93 4.93l1.42 1.42m11.3 11.3 1.42 1.42M4.93 19.07l1.42-1.42m11.3-11.3 1.42-1.42"/>';
        $moon = '<path d="M20.5 14.4A8.8 8.8 0 0 1 9.6 3.5 8.8 8.8 0 1 0 20.5 14.4Z"/>';
        $system = '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8m-4-4v4"/>';
        $path = $kind === 'system' ? $system : ($kind === 'light' ? $sun : $moon);
        if ($kind !== 'system' && $family === 'contrast') {
            $path = '<circle cx="12" cy="12" r="9"/><path fill="currentColor" d="' . ($kind === 'light' ? 'M12 3a9 9 0 0 0 0 18Z' : 'M12 3a9 9 0 0 1 0 18Z') . '"/>';
        } elseif ($kind !== 'system' && $family === 'solid') {
            $path = $kind === 'light' ? str_replace('<circle ', '<circle fill="currentColor" ', $sun) : str_replace('<path ', '<path fill="currentColor" ', $moon);
        }
        return '<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">' . $path . '</svg>';
    }
}

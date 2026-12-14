/**
 * Light / Dark for Joomla.
 *
 * @package    ColorMode
 * @copyright  Copyright (C) 2026 Yann Gomiero
 * @license    GNU General Public License version 2 or later; see LICENSE.txt
 */
(() => {
    'use strict';
    const config = window.JoomlaColorModeConfig;
    if (!config || window.JoomlaColorMode) return;
    const root = document.documentElement;
    const system = window.matchMedia('(prefers-color-scheme: dark)');
    const valid = value => ['light', 'dark', 'auto'].includes(value);
    let mode = config.defaultMode;
    let controls = [];
    let mounted = false;
    const originalLogos = new WeakMap();

    /**
     * Storage is optional: blocked access, malformed data and expiry all resolve
     * to the configured default. A manual choice never requires a server call.
     */
    function readPreference() {
        if (!config.remember) return config.defaultMode;
        try {
            const stored = JSON.parse(localStorage.getItem(config.key));
            if (stored && valid(stored.mode) && Number.isFinite(stored.expires) && stored.expires > Date.now()) return stored.mode;
            localStorage.removeItem(config.key);
        } catch { /* Storage can be unavailable in private or restricted browsing. */ }
        return config.defaultMode;
    }

    /** Preserve each original image once so a missing variant restores the template. */
    function updateLogos(theme) {
        config.logos.forEach(selector => document.querySelectorAll(selector).forEach(img => {
            if (!(img instanceof HTMLImageElement)) return;
            if (!originalLogos.has(img)) originalLogos.set(img, {src: img.getAttribute('src'), srcset: img.getAttribute('srcset')});
            const original = originalLogos.get(img);
            const target = theme === 'dark' ? config.logoDark : config.logoLight;
            if (target) {
                img.src = target;
                // A responsive candidate could otherwise override the selected variant.
                img.removeAttribute('srcset');
            } else {
                if (original.src !== null) img.setAttribute('src', original.src);
                if (original.srcset !== null) img.setAttribute('srcset', original.srcset);
            }
        }));
    }

    /** Synchronize the page and every visible module from one preference state. */
    function apply(announce = false) {
        const theme = mode === 'auto' ? (system.matches ? 'dark' : 'light') : mode;
        root.dataset.colormode = theme;
        root.dataset.colormodePreference = mode;
        root.dataset.colormodePalette = config.palette === 'standard' && (theme === 'dark' || config.applyLight) ? 'on' : 'off';
        root.dataset.colormodeCassiopeia = config.cassiopeia ? 'on' : 'off';
        root.dataset.colormodeFiloveya = config.filoveya ? 'on' : 'off';
        root.style.colorScheme = theme;
        if (config.bridge) {
            root.dataset.theme = theme;
            root.dataset.bsTheme = theme;
        }
        controls.forEach(control => {
            const toggle = control.querySelector('[data-cm-toggle]');
            const action = theme === 'dark' ? config.words.toLight : config.words.toDark;
            toggle.setAttribute('aria-label', action);
            toggle.title = action;
            toggle.setAttribute('aria-pressed', String(theme === 'dark'));
            control.querySelector('.cm-label').textContent = config.words[theme];
            const auto = control.querySelector('[data-cm-auto]');
            if (auto) {
                auto.setAttribute('aria-pressed', String(mode === 'auto'));
                auto.title = config.words.system;
            }
            if (announce) control.querySelector('[data-cm-status]').textContent = mode === 'auto' ? config.words.auto + ' · ' + config.words[theme] : config.words[theme];
        });
        if (mounted) updateLogos(theme);
        document.dispatchEvent(new CustomEvent('colormode:change', {detail: {mode, theme}}));
    }

    /** Only explicit choices renew the expiry; reading the page does not extend it. */
    function choose(value) {
        if (!valid(value)) return;
        mode = value;
        if (config.remember) {
            try { localStorage.setItem(config.key, JSON.stringify({mode, expires: Date.now() + config.days * 86400000})); } catch {}
        }
        apply(true);
    }

    mode = readPreference();
    apply();
    // Exposed only for template integrations; no network or tracking.
    window.JoomlaColorMode = Object.freeze({set: choose, get: () => ({mode, theme: root.dataset.colormode})});

    /** Bind after server-rendered slots exist; an absent module still allows theming. */
    function mount() {
        controls = Array.from(document.querySelectorAll('.cm-switcher'));
        mounted = true;
        controls.forEach(control => {
            if (config.mount && control.id === 'cm-switcher') {
                const target = document.querySelector(config.mount);
                if (target && target !== control && !control.contains(target)) {
                    target.appendChild(control);
                    control.classList.add('cm-inline');
                }
            }
            control.querySelector('[data-cm-toggle]').addEventListener('click', () => choose(root.dataset.colormode === 'dark' ? 'light' : 'dark'));
            control.querySelector('[data-cm-auto]')?.addEventListener('click', () => choose('auto'));
            control.hidden = false;
        });
        apply();
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount, {once: true});
    else mount();
    // Device changes affect automatic mode only; manual choices remain authoritative.
    system.addEventListener('change', () => { if (mode === 'auto') apply(); });
    // Other tabs and back/forward cache restores can carry a more recent preference.
    window.addEventListener('storage', event => {
        if (config.remember && (event.key === config.key || event.key === null)) { mode = readPreference(); apply(); }
    });
    window.addEventListener('pageshow', event => { if (event.persisted) { mode = readPreference(); apply(); } });
})();

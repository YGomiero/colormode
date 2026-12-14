<?php
/**
 * Light / Dark for Joomla.
 *
 * @package    ColorMode
 * @copyright  Copyright (C) 2026 Yann Gomiero
 * @license    GNU General Public License version 2 or later; see LICENSE.txt
 */
namespace Joomla\Plugin\System\Colormode\Extension;

defined('_JEXEC') or die;

use Joomla\CMS\Event\Application\BeforeCompileHeadEvent;
use Joomla\CMS\Event\Application\AfterRenderEvent;
use Joomla\CMS\Language\Text;
use Joomla\CMS\Plugin\CMSPlugin;
use Joomla\CMS\Uri\Uri;
use Joomla\Event\SubscriberInterface;
use Joomla\Plugin\System\Colormode\Support\Settings;

/**
 * Own the page-wide preference while leaving placement to Joomla modules.
 *
 * Head assets must run before the first paint. Controls are inserted after module
 * rendering, so Joomla has already resolved menu assignments and access levels.
 * Neither phase alters template files, content records or user profiles.
 */
final class Colormode extends CMSPlugin implements SubscriberInterface
{
    private bool $active = false;

    public static function getSubscribedEvents(): array
    {
        return ['onBeforeCompileHead' => 'prepare', 'onAfterRender' => 'render'];
    }

    /** Register validated settings and synchronous theme boot on full HTML pages. */
    public function prepare(BeforeCompileHeadEvent $event): void
    {
        $app = $event->getApplication();
        $doc = $event->getDocument();
        if (!$app->isClient('site') || $doc->getType() !== 'html'
            || $app->getInput()->getCmd('tmpl') === 'component' || $this->active) {
            return;
        }
        $this->active = true;
        $this->loadLanguage();
        $p = $this->params;
        $root = rtrim(Uri::root(true), '/') . '/';
        $config = [
            'defaultMode' => Settings::choice($p->get('default_mode'), ['auto','light','dark'], 'auto'),
            'remember' => (bool) $p->get('remember', 1),
            'days' => Settings::number($p->get('days'), 1, 730, 180),
            'key' => 'joomla-colormode:' . $root,
            'palette' => Settings::choice($p->get('palette'), ['standard','native'], 'standard'),
            'applyLight' => (bool) $p->get('apply_light', 0),
            'bridge' => (bool) $p->get('bridge', 1),
            'cassiopeia' => (bool) $p->get('cassiopeia', 1),
            'filoveya' => (bool) $p->get('filoveya', 1),
            'mount' => Settings::selectors($p->get('mount', ''))[0] ?? '',
            'logos' => $p->get('logo_mode', 'auto') === 'manual'
                ? Settings::selectors($p->get('logo_selector', ''))
                : ['.container-header .navbar-brand img', '.container-header .brand-logo img', 'img.jf-logo'],
            'logoLight' => Settings::image($p->get('logo_light'), $root),
            'logoDark' => Settings::image($p->get('logo_dark'), $root),
            'words' => [
                'toLight' => Text::_('PLG_SYSTEM_COLORMODE_TO_LIGHT'),
                'toDark' => Text::_('PLG_SYSTEM_COLORMODE_TO_DARK'),
                'light' => Text::_('PLG_SYSTEM_COLORMODE_LIGHT'),
                'dark' => Text::_('PLG_SYSTEM_COLORMODE_DARK'),
                'auto' => Text::_('PLG_SYSTEM_COLORMODE_AUTO'),
                'system' => Text::_('PLG_SYSTEM_COLORMODE_SYSTEM_ACTION'),
            ],
        ];
        $wa = $doc->getWebAssetManager();
        // The small non-deferred boot applies the saved preference before body rendering.
        $wa->addInlineScript('window.JoomlaColorModeConfig=' . json_encode($config, JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT | JSON_THROW_ON_ERROR) . ';', ['name' => 'plg.colormode.config', 'position' => 'before'], [], ['plg.colormode']);
        $wa->registerAndUseScript('plg.colormode', 'media/plg_system_colormode/js/colormode.js', ['version' => '1.0.3']);
        $wa->registerAndUseStyle('plg.colormode', 'media/plg_system_colormode/css/colormode.css', ['version' => '1.0.3']);
        $wa->addInlineStyle($this->paletteCss(), ['name' => 'plg.colormode.palette'], [], ['plg.colormode']);
    }

    /** Build CSS only from validated colors, bounded numbers and simple selectors. */
    private function paletteCss(): string
    {
        $defaults = [
            'light' => ['bg'=>'#f5f7fb','surface'=>'#ffffff','text'=>'#203047','muted'=>'#52637a','border'=>'#ccd6e3','accent'=>'#285ecb'],
            'dark' => ['bg'=>'#111b2b','surface'=>'#19273a','text'=>'#e1e8f4','muted'=>'#b9cdeb','border'=>'#40536e','accent'=>'#a5c4ff'],
        ];
        $css = '';
        foreach ($defaults as $theme => $colors) {
            $css .= 'html[data-colormode="' . $theme . '"]{';
            foreach ($colors as $name => $fallback) {
                $css .= '--cm-' . $name . ':' . Settings::color($this->params->get($theme . '_' . $name), $fallback) . ';';
            }
            $css .= '}';
        }
        $css .= ':root{--cm-offset:' . Settings::number($this->params->get('offset'), 8, 160, 20) . 'px;--cm-size:' . Settings::number($this->params->get('size'), 44, 64, 46) . 'px;}';
        $targets = Settings::selectors($this->params->get('surface_selectors', ''));
        foreach ($targets as $target) {
            $css .= 'html[data-colormode-palette=on] body ' . $target . '{background:var(--cm-surface);color:var(--cm-text);border-color:var(--cm-border);}';
            $css .= 'html[data-colormode-palette=on] body ' . $target . ' a{color:var(--cm-accent);}';
        }
        return $css;
    }

    /**
     * Replace rendered module slots, or fall back to one floating control.
     *
     * The marker contains only an integer module ID and a fixed alignment token.
     * It carries no visitor preference: shared HTML caches remain user-neutral,
     * and the browser applies its own stored preference on every page load.
     */
    public function render(AfterRenderEvent $event): void
    {
        if (!$this->active) {
            return;
        }
        $app = $event->getApplication();
        $body = $app->getBody();
        if (stripos($body, '</body>') === false || str_contains($body, 'id="cm-switcher"')) {
            return;
        }
        $e = static fn ($v) => htmlspecialchars((string) $v, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
        $family = Settings::choice($this->params->get('icons'), ['outline','solid','contrast','custom'], 'outline');
        $position = Settings::choice($this->params->get('position'), ['bottom-right','bottom-left','top-right','top-left'], 'bottom-right');
        $shape = Settings::choice($this->params->get('shape'), ['pill','rounded','square'], 'pill');
        $style = $this->params->get('show_label', 1) ? ' cm-with-label' : '';
        $html = '<div id="cm-switcher" class="cm-switcher cm-' . $position . ' cm-' . $shape . $style . '" role="group" aria-label="' . $e(Text::_('PLG_SYSTEM_COLORMODE_THEME')) . '" hidden>';
        $html .= '<button type="button" class="cm-toggle" data-cm-toggle aria-pressed="false" aria-label="' . $e(Text::_('PLG_SYSTEM_COLORMODE_TO_DARK')) . '">';
        foreach (['light','dark'] as $kind) {
            $src = $family === 'custom' ? Settings::image($this->params->get('icon_' . $kind), rtrim(Uri::root(true), '/') . '/') : '';
            $icon = $src ? '<img src="' . $e($src) . '" width="22" height="22" alt="">' : Settings::svg($family, $kind);
            $html .= '<span class="cm-icon cm-icon-' . $kind . '" aria-hidden="true">' . $icon . '</span>';
        }
        $html .= '<span class="cm-label"></span></button>';
        if ($this->params->get('show_auto', 1)) {
            $html .= '<button type="button" class="cm-auto" data-cm-auto aria-pressed="false" aria-label="' . $e(Text::_('PLG_SYSTEM_COLORMODE_SYSTEM_ACTION')) . '">' . Settings::svg('outline', 'system') . '</button>';
        }
        $html .= '<span class="cm-sr-only" role="status" aria-live="polite" data-cm-status></span></div>';
        // Module placeholders respect Joomla's own access, menu and publication rules.
        $placement = Settings::choice($this->params->get('placement'), ['auto','module','floating'], 'auto');
        // Count actual rendered slots, not database rows: unpublished or restricted
        // modules must not suppress the automatic floating fallback.
        $count = 0;
        $body = preg_replace_callback('~<!--colormode-module:([0-9]+):(start|center|end)-->~',
            static function ($match) use ($html, $placement, &$count) {
                ++$count;
                if ($placement === 'floating') return '';
                $control = str_replace(['id="cm-switcher"', 'class="cm-switcher '],
                    ['id="cm-switcher-module-' . $match[1] . '-' . $count . '"', 'class="cm-switcher cm-inline '], $html);
                return '<div class="cm-module cm-align-' . $match[2] . '">' . $control . '</div>';
            }, $body);
        if ($placement === 'floating' || ($placement === 'auto' && $count === 0)) {
            $body = preg_replace('~</body>~i', $html . '</body>', $body, 1);
        }
        $app->setBody($body);
    }
}

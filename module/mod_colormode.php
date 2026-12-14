<?php
/**
 * Light / Dark for Joomla.
 *
 * @package    ColorMode
 * @copyright  Copyright (C) 2026 Yann Gomiero
 * @license    GNU General Public License version 2 or later; see LICENSE.txt
 */
defined('_JEXEC') or die;
use Joomla\CMS\Helper\ModuleHelper;
use Joomla\CMS\Plugin\PluginHelper;
// The system plugin owns the theme settings and renders controls after the page.
if (!PluginHelper::isEnabled('system', 'colormode')) return;
require ModuleHelper::getLayoutPath('mod_colormode', $params->get('layout', 'default'));

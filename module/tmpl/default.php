<?php
/**
 * Light / Dark for Joomla.
 *
 * @package    ColorMode
 * @copyright  Copyright (C) 2026 Yann Gomiero
 * @license    GNU General Public License version 2 or later; see LICENSE.txt
 */
defined('_JEXEC') or die;
$align = $params->get('align', 'start');
if (!in_array($align, ['start','center','end'], true)) $align = 'start';
// Keep cached module output independent of a visitor's theme. The system plugin
// replaces this slot after Joomla has rendered the selected template position.
echo '<!--colormode-module:' . (int) $module->id . ':' . $align . '-->';

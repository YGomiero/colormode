<?php
/**
 * Light / Dark for Joomla.
 *
 * @package    ColorMode
 * @copyright  Copyright (C) 2026 Yann Gomiero
 * @license    GNU General Public License version 2 or later; see LICENSE.txt
 */
defined('_JEXEC') or die;

use Joomla\CMS\Extension\PluginInterface;
use Joomla\CMS\Plugin\PluginHelper;
use Joomla\DI\Container;
use Joomla\DI\ServiceProviderInterface;
use Joomla\Event\DispatcherInterface;
use Joomla\Plugin\System\Colormode\Extension\Colormode;

return new class implements ServiceProviderInterface {
    public function register(Container $container): void
    {
        $container->set(PluginInterface::class, static function (Container $container) {
            $config = (array) PluginHelper::getPlugin('system', 'colormode');
            // Joomla 6 accepts config directly; retain the Joomla 5 constructor contract.
            return version_compare(JVERSION, '6.0', '>=')
                ? new Colormode($config)
                : new Colormode($container->get(DispatcherInterface::class), $config);
        });
    }
};

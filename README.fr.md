# ☀️ Light / Dark 🌙

**Un affichage clair ou sombre confortable, avec un choix mémorisé sur votre appareil.**

[🇬🇧 Read in English](README.md) · [📦 Télécharger](https://github.com/YGomiero/colormode/releases/tag/1.0.3) · [💬 Support](https://github.com/YGomiero/colormode/issues)

[![Version](https://img.shields.io/badge/version-1.0.3-315fa8)](https://github.com/YGomiero/colormode/releases/tag/1.0.3)
[![License](https://img.shields.io/badge/license-GPL--2.0--or--later-23835d)](LICENSE.txt)
![Joomla](https://img.shields.io/badge/tested-Joomla_6.2.2-485f92)
![Languages](https://img.shields.io/badge/languages-EN_%7C_FR-7962a5)
[![Support](https://img.shields.io/badge/support-GitHub_Issues-394558)](https://github.com/YGomiero/colormode/issues)

![Light / Dark — illustration du passage du clair au sombre](assets/light-dark-banner.svg)

Un plugin système Joomla libre et gratuit, accompagné d’un module facultatif, développé par **Yann Gomiero**. Cassiopeia est pris en charge par défaut. Aucun compte, abonnement ou service externe n’est nécessaire au fonctionnement.

## ✨ Un thème à votre image

- ☀️ **Clair, sombre ou automatique** : suivre le réglage de l’appareil ou choisir manuellement.
- 🧩 **Une place adaptée** : module natif Joomla, bouton flottant ou repli automatique sans doublon.
- 🎨 **Des détails personnalisables** : trois familles d’icônes, images personnelles, formes, tailles et palettes de couleurs.
- 🖼️ **Un logo adapté** : variantes claire et sombre sélectionnées dans la médiathèque Joomla.
- 🧭 **Le choix du visiteur respecté** : commandes au clavier, focus visible, réduction des animations et cibles d’au moins 44 pixels.
- 🔒 **Une préférence locale** : stockage facultatif dans le navigateur, 180 jours par défaut, sans suivi.
- 🔄 **Des mises à jour natives** : le gestionnaire Joomla utilise le flux public GitHub.

## 🚀 Installation

1. Télécharger **pkg_colormode-1.0.3.zip** depuis les [Releases](https://github.com/YGomiero/colormode/releases/tag/1.0.3), et non l’archive des sources GitHub.
2. L’installer dans **Système → Installation → Extensions**.
3. Activer **Système — Clair / sombre** dans les plugins, avec un accès Public.
4. Facultativement, publier un module de site **Clair / sombre** dans une position du template et choisir ses pages.

Dans l’onglet **Bouton et icônes** du plugin, choisir Automatique, Module uniquement ou Bouton flottant uniquement. Les couleurs et icônes sont communes aux modules. Les couleurs claires existantes du template sont conservées par défaut.

## Désinstallation

Dans **Système → Gestion → Extensions**, le plugin et le module peuvent être désinstallés séparément. Désinstaller le paquet **Light / Dark** retire l’ensemble. Sans le plugin, le module restant n’affiche plus de bascule. Une mise à jour ou une réinstallation du paquet réinstalle les deux extensions. La désinstallation du plugin efface ses paramètres ; une simple mise à jour les conserve.

## 📚 Documentation et compatibilité

[Guide français](docs/README.fr.md) · [Guide anglais](docs/README.en.md) · [Notes de développement](docs/ARCHITECTURE.md) · [Validation](docs/VALIDATION.md)

Fonctionnement vérifié sur **Joomla 6.2.2, PHP 8.3.30 et Cassiopeia**. Le code prévoit le constructeur Joomla 5.4, mais cette version n’a pas été testée en fonctionnement. Les templates et extensions très personnalisés peuvent nécessiter une adaptation CSS ; ce n’est pas un convertisseur universel de couleurs. L’administration n’est pas modifiée.

## 💬 Support et contributions

[Signaler un problème](https://github.com/YGomiero/colormode/issues/new?template=bug.yml) ou [proposer une amélioration](https://github.com/YGomiero/colormode/issues/new?template=feature.yml). Le français et l’anglais sont acceptés. Préciser les versions de Joomla/PHP, le template et les étapes de reproduction. Ne jamais publier de mots de passe ni de données personnelles. Voir [SUPPORT.md](SUPPORT.md).

Logiciel libre et gratuit sous [GPL version 2 ou ultérieure](LICENSE.txt). Joomla est une marque d’Open Source Matters, Inc. Ce projet indépendant n’est ni affilié au projet Joomla ni approuvé par celui-ci.

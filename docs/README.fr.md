# ColorMode — 1.0.6

Extension Joomla libre, GPL-2.0-or-later, par Yann Gomiero. Le package contient le plugin système et un module de site facultatif. Aucun contenu, compte, dépendance au forum ou service externe n’est inclus.

## Installation

1. Dans Système → Installation → Extensions, installer `pkg_colormode-1.0.6.zip`.
2. Dans Système → Gestion → Plugins, activer **Système — ColorMode**, accès Public.
3. Ouvrir le site public. Cassiopeia est pris en charge par défaut. Les couleurs claires d’origine sont conservées.

## Le placer dans un module

Dans Contenu → Modules de site, créer un module **ColorMode** (ou utiliser celui créé par Joomla à l’installation). Choisir une position du template, publier le module et régler son assignation aux menus. Masquer son titre si souhaité. Les alignements gauche, centre et droite sont disponibles.

Dans le plugin, onglet **Bouton et icônes**, le réglage **Afficher la bascule** propose :
- Automatique : module s’il est publié sur la page, bouton flottant sinon ; aucun doublon flottant.
- Module uniquement : aucun bouton sur les pages sans module.
- Bouton flottant uniquement : ignore les emplacements du module.

Plusieurs modules publiés sont synchronisés. Positions, droits d’accès et dates de publication restent gérés par Joomla. Les icônes et couleurs sont communes et se règlent dans le plugin. Sur Cassiopeia, la position `menu` place la commande dans l’en-tête ; d’autres positions, dont le pied de page, sont possibles.

## Personnalisation

Choix initial clair, sombre ou automatique selon l’appareil ; trois familles d’icônes, images personnalisées, texte facultatif, taille, forme et position flottante. Le petit écran permet de revenir au choix automatique.

Dans **Intégration**, les champs **Logo en mode clair** et **Logo en mode sombre** disposent du bouton **Sélectionner** ouvrant la médiathèque Joomla. Le logo Cassiopeia est détecté automatiquement. Pour un autre template, le mode avancé accepte une classe ou un identifiant de l’image elle-même. L’image d’origine est conservée lorsque le champ correspondant est vide. Seules les images locales sous images/ ou media/ sont acceptées (PNG, JPG, WebP, SVG). Les balises picture avec sources multiples ne sont pas prises en charge.

Les couleurs de page, surfaces, textes, bordures et liens sont configurables. Les zones très personnalisées peuvent nécessiter une classe ou un identifiant dans **Autres zones à adapter**. Le mode **Template uniquement** transmet les attributs de thème sans appliquer la palette. Désactiver toute autre bascule du template pour éviter des préférences concurrentes.

## Confidentialité et accessibilité

Préférence stockée uniquement dans le navigateur, par site et sous-dossier, pour 180 jours par défaut (modifiable ou désactivable). Aucun envoi réseau, cookie, suivi ou compte créé. L’expiration est vérifiée au chargement ; les navigateurs peuvent supprimer leurs données plus tôt. En stockage bloqué, le bouton continue de fonctionner sans mémorisation. Focus clavier visible, boutons nommés, cibles d’au moins 44 px, réduction des animations respectée, commande masquée à l’impression.

## Compatibilité et limites

Prévu pour Joomla 5.4 et 6, PHP 8.1 minimum, en respectant les exigences PHP propres à Joomla. Installation et fonctionnement vérifiés sur **Joomla 6.2.2, PHP 8.3.30, Cassiopeia**. Joomla 5.4 n’a pas été testé en fonctionnement. Ce n’est pas un convertisseur universel de CSS : un template ou une extension très personnalisés peuvent nécessiter une adaptation. Pas de modification de l’administration ni des fenêtres tmpl=component.

Le plugin et le module peuvent être désinstallés individuellement dans **Système → Gestion → Extensions**. Sans le plugin, le module restant n’affiche rien. Désinstaller le package retire les extensions restantes. Une réinstallation ou mise à jour du package réinstalle les deux extensions. Désinstaller le plugin efface ses réglages ; une mise à jour les conserve. Après désinstallation, la préférence locale expire suivant sa durée. Les mises à jour sont proposées par le gestionnaire natif de Joomla, à partir du flux public GitHub. Le téléchargement manuel du package reste disponible.

## Convert Forms

Les formulaires Convert Forms suivent automatiquement la palette active pour les fonds, libellés, choix, textes saisis et bordures. Le mode clair d’origine est conservé si « Appliquer aussi la palette claire » est désactivé. Testé avec Convert Forms 6.0.0-RC24 Free, une préversion, sur Cassiopeia. Aucun formulaire de démonstration ni Convert Forms ne sont inclus dans le package. Les couleurs explicitement forcées sur des éléments personnalisés peuvent encore nécessiter une adaptation.

La version 1.0.3 renforce également le contraste du texte saisi en mode sombre lorsque les champs imposent leur propre couleur. Cet ajustement nécessite la palette du plugin ; le mode « Template uniquement » reste inchangé. Le correctif équivalent a été confirmé par un utilisateur de Convert Forms 5.2.7 Pro.

## Listes de soumissions Convert Forms

En mode sombre avec la palette du plugin, les tableaux conservent des textes et liens lisibles et une alternance de fonds sombres. Les cellules et bordures des fiches détaillées sont également adaptées. Les badges de statut et boutons conservent leurs couleurs. Le mode clair et les palettes gérées uniquement par le template restent inchangés.

from pathlib import Path
import xml.etree.ElementTree as ET,shutil,json,zipfile,hashlib
r=Path(__file__).resolve().parent;p=r/'plugin'
strings={
'NAME':('Système — Clair / sombre','System - Light / Dark'),
'XML_DESCRIPTION':('Bascule clair/sombre autonome, compatible Cassiopeia. Choix automatique selon l’appareil, préférence mémorisée localement, icônes et couleurs personnalisables. Aucun service externe. Activez le plugin puis ouvrez le site public.','Standalone light/dark switch with Cassiopeia support. System preference, local preference storage, configurable icons and colors. No external service. Enable the plugin, then open the frontend.'),
'GENERAL':('Comportement','Behavior'),'APPEARANCE':('Bouton et icônes','Button and icons'),'COLORS':('Couleurs','Colors'),'INTEGRATION':('Intégration','Integration'),
'THEME':('Apparence du site','Site appearance'),'LIGHT':('Clair','Light'),'DARK':('Sombre','Dark'),'AUTO':('Automatique','Automatic'),'TO_LIGHT':('Passer en mode clair','Switch to light mode'),'TO_DARK':('Passer en mode sombre','Switch to dark mode'),'SYSTEM_ACTION':('Suivre le thème de mon appareil','Follow my device theme'),
'DEFAULT':('Mode initial','Initial mode'),'DEFAULT_DESC':('Utilisé tant que le visiteur n’a pas choisi de préférence. Automatique suit les réglages de son appareil.','Used until the visitor chooses a preference. Automatic follows the device setting.'),
'REMEMBER':('Mémoriser le choix sur cet appareil','Remember the choice on this device'),'REMEMBER_DESC':('Stockage local du navigateur, sans cookie, sans compte et sans transmission. Les différents sites et sous-dossiers restent indépendants.','Browser local storage, without cookies, accounts or transmission. Sites and subdirectories have separate preferences.'),
'DAYS':('Durée de mémorisation (jours)','Remember for (days)'),
'SHOW_AUTO':('Bouton « suivre mon appareil »','Follow-device button'),'SHOW_AUTO_DESC':('Affiche une petite icône d’écran pour revenir au mode automatique après un choix manuel.','Shows a small monitor icon to return to automatic mode after a manual choice.'),
'PALETTE':('Application des couleurs','Color application'),'STANDARD':('Palette du plugin (recommandé)','Plugin palette (recommended)'),'NATIVE':('Template uniquement (attributs de thème)','Template only (theme attributes)'),
'PALETTE_DESC':('La palette habille les éléments standards et Cassiopeia. Le mode template uniquement laisse les couleurs au template et expose les attributs de thème.','The palette styles standard elements and Cassiopeia. Template-only mode delegates colors to the template and exposes theme attributes.'),
'APPLY_LIGHT':('Appliquer aussi la palette claire','Also apply the light palette'),'APPLY_LIGHT_DESC':('Non conserve les couleurs claires d’origine du template. Les couleurs du bouton restent configurables dans les deux modes.','No preserves the template’s original light colors. Button colors remain configurable in both modes.'),
'PLACEMENT':('Afficher la bascule','Switch placement'),'PLACEMENT_DESC':('Automatique : utilise le module lorsqu’il est publié sur la page, sinon affiche le bouton flottant. Module uniquement : aucun bouton sur les pages sans module.','Automatic: use the module when published on the page, otherwise show the floating control. Module only: no control on pages without a module.'),'PLACE_AUTO':('Automatique : module ou bouton flottant','Automatic: module or floating control'),'PLACE_MODULE':('Module uniquement','Module only'),'PLACE_FLOAT':('Bouton flottant uniquement','Floating control only'),
'POSITION':('Position du bouton','Button position'),'BR':('En bas à droite','Bottom right'),'BL':('En bas à gauche','Bottom left'),'TR':('En haut à droite','Top right'),'TL':('En haut à gauche','Top left'),
'OFFSET':('Distance du bord (px)','Distance from edge (px)'),'SIZE':('Taille minimale du bouton (px)','Minimum button size (px)'),
'LABEL':('Afficher le nom du mode','Show mode name'),'SHAPE':('Forme du bouton','Button shape'),'PILL':('Pilule','Pill'),'ROUNDED':('Rectangle arrondi','Rounded rectangle'),'SQUARE':('Angles discrets','Subtle corners'),
'ICONS':('Famille d’icônes','Icon family'),'OUTLINE':('Soleil / lune — trait fin','Sun / moon — outline'),'SOLID':('Soleil / lune — pleines','Sun / moon — solid'),'CONTRAST':('Disques contrastés','Contrast discs'),'CUSTOM':('Mes images / logos','My images / logos'),
'ICON_DESC':('L’icône représente l’action suivante : le soleil active le mode clair, la lune active le mode sombre. Images personnalisées locales PNG, JPG, WebP ou SVG ; icônes standards en secours.','The icon indicates the next action: sun switches to light, moon switches to dark. Custom local PNG, JPG, WebP or SVG images; standard icons are the fallback.'),
'ICON_LIGHT':('Image pour passer en mode clair','Image for switching to light'),'ICON_DARK':('Image pour passer en mode sombre','Image for switching to dark'),
'LIGHT_COLORS':('Palette claire','Light palette'),'DARK_COLORS':('Palette sombre','Dark palette'),
'BG':('Fond de page','Page background'),'SURFACE':('Surfaces et bouton','Surfaces and control'),'TEXT':('Texte principal','Primary text'),'MUTED':('Texte secondaire','Secondary text'),'BORDER':('Bordures','Borders'),'ACCENT':('Liens et focus','Links and focus'),
'COLORS_DESC':('Conservez un contraste suffisant entre le texte et les fonds. Les valeurs par défaut reprennent l’esprit du forum.','Keep enough contrast between text and backgrounds. Defaults follow the forum’s palette.'),
'CASSIOPEIA':('Adapter Cassiopeia et ses templates enfants','Adapt Cassiopeia and child templates'),'CASSIOPEIA_DESC':('Activé par défaut : en-tête, pied de page, menus, modules et formulaires natifs Joomla.','Enabled by default: header, footer, menus, modules and native Joomla forms.'),
'FILOVEYA':('Adapter le forum si présent','Adapt the forum when present'),
'BRIDGE':('Attributs compatibles avec les templates','Template-compatible attributes'),'BRIDGE_DESC':('Synchronise data-theme et data-bs-theme en plus de data-colormode. Désactivez toute autre bascule de thème sur le site pour éviter deux réglages concurrents.','Synchronizes data-theme and data-bs-theme in addition to data-colormode. Disable other theme switches on the site to avoid competing preferences.'),
'MOUNT':('Placer le bouton dans un élément existant','Place control inside an existing element'),'MOUNT_DESC':('Facultatif : une classe ou un identifiant CSS, par exemple .container-nav ou #theme-switch. Le bouton est ajouté dans le premier élément trouvé ; sinon il reste flottant.','Optional: a CSS class or ID, e.g. .container-nav or #theme-switch. Appends to the first match; otherwise keeps the floating position.'),
'SURFACES':('Autres zones à adapter','Additional surfaces to adapt'),'SURFACES_DESC':('Une classe ou un identifiant par ligne, par exemple .mon-bandeau ou #bloc-presentation. Ces zones utilisent la couleur de surface et de texte choisie. Pas de sélecteurs complexes.','One class or ID per line, e.g. .my-ribbon or #intro-block. These areas use the chosen surface and text colors. No complex selectors.'),
'LOGO_MODE':('Repérer le logo dans le template','Find the template logo'),'LOGO_AUTO':('Automatique — Cassiopeia','Automatic — Cassiopeia'),'LOGO_MANUAL':('Ciblage manuel (avancé)','Manual targeting (advanced)'),'LOGO_SELECTOR':('Sélecteur CSS de l’image du logo','Logo image CSS selector'),'LOGO_DESC':('Facultatif : classe ou identifiant de l’image elle-même (pas de son conteneur), par exemple .brand-logo. Images img simples uniquement ; gardez le texte alternatif existant.','Optional: class or ID of the image itself (not its container), e.g. .brand-logo. Plain img elements only; existing alternative text is preserved.'),
'LOGO_LIGHT':('Logo en mode clair','Light-mode logo'),'LOGO_DARK':('Logo en mode sombre','Dark-mode logo')}
prefix='PLG_SYSTEM_COLORMODE_'
for lang,idx in [('fr-FR',0),('en-GB',1)]:
 lines=['; Color Mode 1.0.3 — GPL-2.0-or-later', 'PLG_SYSTEM_COLORMODE="'+strings['NAME'][idx]+'"']+[prefix+k+'="'+v[idx].replace('"','\\"')+'"' for k,v in strings.items()]
 for suffix in ['.ini','.sys.ini']:(p/'language'/lang/('plg_system_colormode'+suffix)).write_text('\n'.join(lines)+'\n',encoding='utf-8')
x=ET.Element('extension',{'type':'plugin','group':'system','method':'upgrade'})
for tag,text in [('name','plg_system_colormode'),('author','Yann Gomiero'),('creationDate','2026-12-14'),('copyright','(C) 2026 Yann Gomiero'),('license','GNU General Public License version 2 or later; see LICENSE.txt'),('authorUrl','https://gomiero.me'),('version','1.0.3'),('description',prefix+'XML_DESCRIPTION')]:ET.SubElement(x,tag).text=text
ET.SubElement(x,'namespace',{'path':'src'}).text='Joomla\\Plugin\\System\\Colormode'
files=ET.SubElement(x,'files');ET.SubElement(files,'folder',{'plugin':'colormode'}).text='services';ET.SubElement(files,'folder').text='src';ET.SubElement(files,'filename').text='LICENSE.txt'
media=ET.SubElement(x,'media',{'destination':'plg_system_colormode','folder':'media'})
for f in ['css','js']:ET.SubElement(media,'folder').text=f
langs=ET.SubElement(x,'languages')
for lang in ['fr-FR','en-GB']:
 for ext in ['.ini','.sys.ini']:ET.SubElement(langs,'language',{'tag':lang}).text=f'language/{lang}/plg_system_colormode{ext}'
ET.SubElement(x,'targetplatform',{'name':'joomla','version':'(5\\.[4-9]|6\\.)'})
ET.SubElement(x,'php_minimum').text='8.1.0'
fields=ET.SubElement(ET.SubElement(x,'config'),'fields',{'name':'params'})
def field(fs,name,label,typ='list',default=None,options=None,desc=None,**attrs):
 a={'name':name,'type':typ,'label':prefix+label,**{k:str(v) for k,v in attrs.items()}}
 if default is not None:a['default']=str(default)
 if desc:a['description']=prefix+desc
 e=ET.SubElement(fs,'field',a)
 for value,key in options or []:ET.SubElement(e,'option',{'value':str(value)}).text=(key if key.startswith('J') else prefix+key)
 return e
def yes(fs,name,label,default=1,desc=None):return field(fs,name,label,'radio',default,[(0,'JNO'),(1,'JYES')],desc,layout='joomla.form.field.radio.switcher',filter='integer')
f=ET.SubElement(fields,'fieldset',{'name':'basic','label':prefix+'GENERAL'})
field(f,'default_mode','DEFAULT',default='auto',options=[('auto','AUTO'),('light','LIGHT'),('dark','DARK')],desc='DEFAULT_DESC')
yes(f,'remember','REMEMBER',desc='REMEMBER_DESC');field(f,'days','DAYS','number',180,min=1,max=730,filter='integer');yes(f,'show_auto','SHOW_AUTO',desc='SHOW_AUTO_DESC')
field(f,'palette','PALETTE',default='standard',options=[('standard','STANDARD'),('native','NATIVE')],desc='PALETTE_DESC');yes(f,'apply_light','APPLY_LIGHT',0,'APPLY_LIGHT_DESC')
f=ET.SubElement(fields,'fieldset',{'name':'appearance','label':prefix+'APPEARANCE'})
field(f,'placement','PLACEMENT',default='auto',options=[('auto','PLACE_AUTO'),('module','PLACE_MODULE'),('floating','PLACE_FLOAT')],desc='PLACEMENT_DESC')
field(f,'position','POSITION',default='bottom-right',options=[('bottom-right','BR'),('bottom-left','BL'),('top-right','TR'),('top-left','TL')]);field(f,'offset','OFFSET','number',20,min=8,max=160,filter='integer');field(f,'size','SIZE','number',46,min=44,max=64,filter='integer');yes(f,'show_label','LABEL')
field(f,'shape','SHAPE',default='pill',options=[('pill','PILL'),('rounded','ROUNDED'),('square','SQUARE')]);field(f,'icons','ICONS',default='outline',options=[('outline','OUTLINE'),('solid','SOLID'),('contrast','CONTRAST'),('custom','CUSTOM')],desc='ICON_DESC')
for theme in ['light','dark']:field(f,'icon_'+theme,'ICON_'+theme.upper(),'media',directory='images',showon='icons:custom')
f=ET.SubElement(fields,'fieldset',{'name':'colors','label':prefix+'COLORS','description':prefix+'COLORS_DESC'})
for theme,colors in [('light',['#f5f7fb','#ffffff','#203047','#52637a','#ccd6e3','#285ecb']),('dark',['#111b2b','#19273a','#e1e8f4','#b9cdeb','#40536e','#a5c4ff'])]:
 field(f,theme+'_heading',theme.upper()+'_COLORS','note',heading='h3')
 for name,color in zip(['bg','surface','text','muted','border','accent'],colors):field(f,theme+'_'+name,name.upper(),'color',color,format='hex',filter='string')
f=ET.SubElement(fields,'fieldset',{'name':'integration','label':prefix+'INTEGRATION'})
yes(f,'cassiopeia','CASSIOPEIA',desc='CASSIOPEIA_DESC');yes(f,'filoveya','FILOVEYA');yes(f,'bridge','BRIDGE',desc='BRIDGE_DESC');field(f,'mount','MOUNT','text',desc='MOUNT_DESC');field(f,'surface_selectors','SURFACES','textarea',desc='SURFACES_DESC',rows=4);field(f,'logo_mode','LOGO_MODE',default='auto',options=[('auto','LOGO_AUTO'),('manual','LOGO_MANUAL')]);field(f,'logo_selector','LOGO_SELECTOR','text',desc='LOGO_DESC',showon='logo_mode:manual')
for theme in ['light','dark']:field(f,'logo_'+theme,'LOGO_'+theme.upper(),'media',directory='images')
ET.indent(x,space='  ');ET.ElementTree(x).write(p/'colormode.xml',encoding='utf-8',xml_declaration=True)
shutil.copy2(r/'LICENSE.txt',p/'LICENSE.txt')
for d in p.rglob('*'):
 if d.is_dir():(d/'index.html').write_text('<!DOCTYPE html><title></title>',encoding='utf-8')
print('Manifest and bilingual settings created:',len(strings),'keys')

from pathlib import Path
import zipfile,hashlib,json
r=Path(__file__).resolve().parent
out=r/'dist';out.mkdir(exist_ok=True)
reports=[]
for folder,name in [('plugin','plg_system_colormode'),('module','mod_colormode')]:
 p=r/folder; archive=out/(name+'-1.0.1.zip')
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for f in sorted(p.rglob('*')):
   if f.is_file(): z.write(f,f.relative_to(p).as_posix())
# Allow individual removal: the optional module already stays inert without the plugin.
manifest = '<?xml version="1.0" encoding="utf-8"?>\n<extension type="package" method="upgrade"><name>Light / Dark</name><packagename>colormode</packagename><version>1.0.1</version><creationDate>2026-12-14</creationDate><author>Yann Gomiero</author><license>GPL-2.0-or-later</license><description>Light / Dark: system plugin and optional site module. Enable the plugin after installation.</description><updateservers><server type="extension" priority="1" name="Light / Dark updates">https://raw.githubusercontent.com/YGomiero/colormode/main/updates.xml</server></updateservers><blockChildUninstall>false</blockChildUninstall><files><file type="plugin" id="colormode" group="system">plg_system_colormode-1.0.1.zip</file><file type="module" id="mod_colormode" client="site">mod_colormode-1.0.1.zip</file></files></extension>'
with zipfile.ZipFile(out/'pkg_colormode-1.0.1.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 z.writestr(zipfile.ZipInfo('pkg_colormode.xml', (2026,12,14,0,0,0)),manifest)
 for name in ['plg_system_colormode','mod_colormode']: z.write(out/(name+'-1.0.1.zip'),name+'-1.0.1.zip')
 for doc in (r/'docs').glob('*.md'): z.write(doc,doc.name)
for f in sorted(out.glob('*.zip')): reports.append({'file':f.name,'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
(out/'checksums.json').write_text(json.dumps(reports,indent=2));print(json.dumps(reports,indent=2))

package=out/'pkg_colormode-1.0.1.zip'
checksum=hashlib.sha256(package.read_bytes()).hexdigest()
update=f'<?xml version="1.0" encoding="utf-8"?>\n<updates><update><name>Light / Dark</name><description>Light and dark themes with Cassiopeia support.</description><element>pkg_colormode</element><type>package</type><version>1.0.1</version><client>site</client><infourl title="Light / Dark 1.0.1">https://github.com/YGomiero/colormode/releases/tag/1.0.1</infourl><downloads><downloadurl type="full" format="zip">https://github.com/YGomiero/colormode/releases/download/1.0.1/pkg_colormode-1.0.1.zip</downloadurl></downloads><tags><tag>stable</tag></tags><targetplatform name="joomla" version="(5\\.[4-9]|6\\.)"/><php_minimum>8.1.0</php_minimum><sha256>{checksum}</sha256></update></updates>\n'
(r/'updates.xml').write_text(update,encoding='utf-8')
(out/'SHA256SUMS').write_text(checksum+'  '+package.name+'\n',encoding='utf-8')

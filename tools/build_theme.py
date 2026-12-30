#!/usr/bin/env python3
"""Build portable XDG icon themes from the artwork in icons/ and collected originals."""
from __future__ import annotations
import argparse
from collections import defaultdict
import configparser
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tarfile
import xml.etree.ElementTree as ET

# Keep the literal <svg> root accepted by GTK MIME sniffers.
ET.register_namespace("", "http://www.w3.org/2000/svg")
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")

SIZES = (16, 24, 32, 48, 64, 96, 128, 256, 512)
CONTEXTS = {'apps':'Applications','actions':'Actions','status':'Status','places':'Places',
            'mimetypes':'MimeTypes','devices':'Devices','emblems':'Emblems'}
THEMES = ('Nirvana', 'Nirvana-Fallback', 'Nirvana-Light', 'Nirvana-Dark', 'Nirvana-Interface')
CURSOR_THEME = 'Bloom'
INK = {'light':'#232629','dark':'#eeeeec'}
ALIASES = {
 'org.kde.dolphin':'dde-file-manager','dolphin':'dde-file-manager',
 'file-manager':'dde-file-manager','org.gnome.Nautilus':'dde-file-manager',
 'kitty':'deepin-terminal','foot':'deepin-terminal','org.kde.konsole':'deepin-terminal',
 'utilities-terminal':'deepin-terminal','vscode':'com.visualstudio.code',
 'code':'com.visualstudio.code','code-oss':'com.visualstudio.code',
 'com.microsoft.VSCode':'com.visualstudio.code','com.opera.opera-gx':'opera-gx',
 'org.gnome.Calculator':'deepin-calculator','accessories-calculator':'deepin-calculator',
 'org.gnome.Calendar':'dde-calendar','org.kde.ark':'deepin-compressor',
 'org.gnome.Loupe':'deepin-image-viewer','org.gnome.FileRoller':'deepin-compressor',
 'org.gnome.DiskUtility':'deepin-diskmanager','org.gnome.SystemMonitor':'deepin-system-monitor',
 # The coloured folders of nirvana_folders.py: the blue one is the folder as it is drawn.
 'folder-blue':'folder',
}


def digest(data): return hashlib.sha256(data).hexdigest()

def link(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    target.symlink_to(os.path.relpath(source, target.parent))


def theme_index(root, inherits, hidden=False):
    directories=[]
    for context in CONTEXTS:
        if not (root/context).is_dir():continue
        for folder in sorted((root/context).iterdir()):
            if folder.is_dir() and any(folder.iterdir()):directories.append(folder.relative_to(root).as_posix())
    text=('[Icon Theme]\nName='+root.name+'\nComment=Deepin Nirvana originals for GTK, Qt and Quickshell\n'
          'Inherits='+','.join(inherits)+'\nExample=system-file-manager\nHidden='+str(hidden).lower()+'\n'
          'Directories='+','.join(directories)+'\n')
    for directory in directories:
        context,size=directory.split('/')
        if size == 'scalable':
            text+=f'\n[{directory}]\nSize=16\nContext={CONTEXTS[context]}\nType=Scalable\nMinSize=12\nMaxSize=512\n'
        elif size.isdigit():
            text+=f'\n[{directory}]\nSize={size}\nContext={CONTEXTS[context]}\nType=Fixed\n'
    (root/'index.theme').write_text(text)


def color(value):
    value=value.strip().lower()
    names={'black':'#000000','white':'#ffffff'};value=names.get(value,value)
    if re.fullmatch(r'#[0-9a-f]{3}',value):value='#'+''.join(c*2 for c in value[1:])
    if re.fullmatch(r'#[0-9a-f]{6}',value):return tuple(int(value[i:i+2],16) for i in (1,3,5))
    m=re.fullmatch(r'rgb\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)',value)
    return tuple(map(int,m.groups())) if m else None


def monochrome_svg(data, ink):
    """Recolor only flat monochrome vectors, preserving holes and opacity."""
    root=ET.fromstring(data)
    if any(e.tag.rsplit('}',1)[-1] in ('image','linearGradient','radialGradient','filter') for e in root.iter()):return None
    paints=[]
    for element in root.iter():
        for attr in ('fill','stroke','color'):
            if attr in element.attrib:
                v=element.get(attr);rgb=color(v)
                if rgb:paints.append(rgb)
                elif v not in ('none','currentColor','inherit','transparent'):return None
        for match in re.finditer(r'(?:fill|stroke|color)\s*:\s*([^;}]+)',element.get('style','')):
            rgb=color(match[1])
            if rgb:paints.append(rgb)
            elif match[1].strip() not in ('none','currentColor','inherit','transparent'):return None
    if any(max(c)-min(c)>4 for c in paints):return None
    levels=[sum(c)/3 for c in paints]
    if levels and max(levels)-min(levels)>64:return None
    # Root fill covers vectors that rely on SVG's implicit black.
    root.set('fill',ink);root.set('color',ink)
    for element in root.iter():
        for attr in ('fill','stroke','color'):
            if color(element.get(attr,'')):element.set(attr,ink)
        if 'style' in element.attrib:
            element.set('style',re.sub(r'((?:fill|stroke|color)\s*:\s*)([^;}]+)',
                lambda m:m[1]+ink if color(m[2]) else m[0],element.get('style')))
    return ET.tostring(root,encoding='utf-8',xml_declaration=True)


def add_cursors(source,output):
    """Ship the original Bloom Xcursor files, with their relative alias links, as a cursor theme."""
    cursors=source/'cursor-icons/bloom'
    if not (cursors/'cursors').is_dir():return []
    shutil.copytree(cursors,output/CURSOR_THEME,symlinks=True)
    shutil.copyfile(source/'licenses/base/deepin-icon-theme.copyright',output/CURSOR_THEME/'COPYRIGHT')
    return [CURSOR_THEME]


def build(source,output):
    if output.exists():raise FileExistsError('Use a new empty output path: '+str(output))
    output.mkdir(parents=True)
    for theme in THEMES:(output/theme).mkdir()
    fallback=output/'Nirvana-Fallback'
    native=source/'theme-icons/bloom'
    for context in CONTEXTS:
        src=(source/'interface-icons/bloom'/context) if context in ('actions','status') else native/context
        shutil.copytree(src,fallback/context,symlinks=True)
    # Inherited assets are entirely local; never rely on source-repository links.
    for f in fallback.rglob('*'):
        if f.is_symlink():
            if not f.exists():raise ValueError('Broken fallback alias: '+str(f))
            if not f.resolve().is_relative_to(fallback):raise ValueError('External fallback alias: '+str(f))
    native_context=defaultdict(set)
    for context in CONTEXTS:
        for f in (fallback/context).rglob('*'):
            if f.is_file():native_context[f.stem].add(context)
    def context_for(name):
        options=native_context.get(name,set())
        if name.startswith(('folder','user-home','user-trash','user-desktop')):return 'places'
        if name.startswith(('application-','audio-x-','video-','text-','image-','x-office-','x-content-','x-media-','x-dia-','x-package-','vnd.')):return 'mimetypes'
        if name.startswith(('notification-','osd_','osd-')):return 'status'
        if name.startswith(('dcc-','edit-')):return 'actions'
        return next((c for c in ('apps','places','mimetypes','devices','status') if c in options),'apps')
    primary={};vectors={};vector_cache={}
    def vector_path(name,context):return output/'Nirvana'/context/'scalable'/(name+'.svg')
    def add_vector_alias(origin,name,context):
        link(vector_path(origin,context),vector_path(name,context));vectors[name]=context;primary[name]=context
    def add_vector(name,data,context):
        # Original SVG artwork is kept as scalable vectors: no resampling and one file per design.
        key=(context,digest(data))
        if key in vector_cache:add_vector_alias(vector_cache[key],name,context);return
        path=vector_path(name,context);path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
        vector_cache[key]=name;vectors[name]=context;primary[name]=context
    artwork={f.stem:f for f in (source/'icons').glob('*_image.svg')}
    canonical={}
    for stem,f in sorted(artwork.items()):
        name=stem.removesuffix('_image');target=f.resolve()
        # Craft application IDs can share a source with a MIME type.
        craft_app=name.startswith(('ai.storyteller.','io.tangencylabs.'))
        source_key=(target, craft_app)
        if source_key in canonical:
            origin,context=canonical[source_key]
            add_vector_alias(origin,name,context)
        else:
            context='apps' if craft_app else context_for(name)
            add_vector(name,target.read_bytes(),context)
            canonical[source_key]=(name,context)
    # Icons with no SVG yet come ready-made in raster/<context>/<size>/ (see tools/make_raster.py):
    # they are only copied, and identical images are stored once and linked.
    raster_cache={};raster_icons=0
    raster=source/'raster'
    folders=sorted(p for p in raster.iterdir() if p.is_dir() and p.name!='glyphs') if raster.is_dir() else []
    for folder in folders:
        context=folder.name
        for master in sorted((folder/'512').glob('*.png')):
            name=master.stem
            if name in primary:continue
            key=(context,digest(master.read_bytes()))
            if key in raster_cache:
                for size in SIZES:link(output/'Nirvana'/context/str(size)/(raster_cache[key]+'.png'),output/'Nirvana'/context/str(size)/(name+'.png'))
            else:
                for size in SIZES:
                    dest=output/'Nirvana'/context/str(size)/(name+'.png');dest.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copyfile(folder/str(size)/(name+'.png'),dest)
                raster_cache[key]=name
            primary[name]=context;raster_icons+=1
    # Desktop IDs differ across distros; use only aliases with genuine original artwork.
    for alias,target in ALIASES.items():
        if alias in primary or target not in primary:continue
        context=primary[target]
        if target in vectors:add_vector_alias(target,alias,context);continue
        for size in SIZES:link(output/'Nirvana'/context/str(size)/(target+'.png'),output/'Nirvana'/context/str(size)/(alias+'.png'))
        primary[alias]=context
    # Explicit app artwork also replaces an existing Bloom Dolphin raster.
    for alias,target in ALIASES.items():
        if target != 'dde-file-manager' or target not in primary:continue
        context=primary[target]
        if target in vectors:
            vector_path(alias,context).unlink(missing_ok=True)
            add_vector_alias(target,alias,context);continue
        for size in SIZES:
            path=output/'Nirvana'/context/str(size)/(alias+'.png')
            path.unlink(missing_ok=True)
            link(path.with_name(target+'.png'),path)
        primary[alias]=context
    # Bloom monochrome vectors remain in Light; Dark uses the interface layer.
    vector_cache={};mono=0
    for context in CONTEXTS:
        for f in sorted((fallback/context).rglob('*.svg')):
            if not f.is_file() or (f.stem in primary and not f.stem.endswith('-symbolic')):continue
            data=f.read_bytes()
            for mode in ('light',):
                converted=monochrome_svg(data,INK[mode])
                if converted is None:continue
                dest=output/('Nirvana-'+mode.title())/f.relative_to(fallback);key=(mode,digest(converted))
                dest.parent.mkdir(parents=True,exist_ok=True)
                if key in vector_cache:link(vector_cache[key],dest)
                else:dest.write_bytes(converted);vector_cache[key]=dest
                mono+=1
                if context in ('actions','status') and not f.stem.endswith(('-symbolic','-dark','-disabled')):
                    symbolic=dest.with_name(dest.stem+'-symbolic.svg')
                    if not symbolic.exists() and not symbolic.is_symlink() and not (fallback/f.relative_to(fallback).parent/symbolic.name).exists():link(dest,symbolic)
    theme_index(output/'Nirvana-Fallback',['hicolor'],True)
    theme_index(output/'Nirvana',['Nirvana-Fallback','hicolor'],True)
    for mode in ('Light','Dark'):theme_index(output/('Nirvana-'+mode),['Nirvana','Nirvana-Fallback','hicolor'])
    from nirvana_interface import apply_interface
    interface_report=apply_interface(output)
    if interface_report.get('undrawn'):raise ValueError('No drawing for: '+', '.join(interface_report['undrawn'][:20]))
    shutil.copytree(source/'licenses',output/'Nirvana/licenses')
    shutil.copyfile(source/'interface-icons/COPYRIGHT',output/'Nirvana/licenses/interface-icons.COPYRIGHT')
    (output/'Nirvana/README.txt').write_text('Built from the Nirvana artwork in icons/ (SVG) and raster/ (PNG where no vector exists) and the original Bloom SVG resources.\nSelect Nirvana-Light or Nirvana-Dark. This is a static XDG icon theme.\n')
    cursor_themes=add_cursors(source,output)
    links=0
    for p in output.rglob('*'):
        if p.is_symlink():
            if not p.exists() or not p.resolve().is_relative_to(output):raise ValueError('Invalid installed link: '+str(p))
            links+=1
    report={'themes':list(THEMES),'cursor_themes':cursor_themes,'primary_names':len(primary),'vector_icons':len(vectors),'raster_icons':raster_icons,'sizes':SIZES,'monochrome_vector_variants':mono,'links_verified':links,'dark_interface':interface_report}
    (output/'build-report.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


def archive(output,destination):
    destination.parent.mkdir(parents=True,exist_ok=True)
    def normalise(info):
        info.uid=info.gid=0;info.uname=info.gname='root';info.mtime=0
        return info
    with tarfile.open(destination,'w:xz',preset=6) as tar:
        for theme in THEMES:tar.add(output/theme,arcname=theme,filter=normalise)
        if (output/CURSOR_THEME).is_dir():tar.add(output/CURSOR_THEME,arcname=CURSOR_THEME,filter=normalise)
        tar.add(output/'build-report.json',arcname='build-report.json',filter=normalise)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--archive',type=Path)
    args=parser.parse_args();report=build(args.source.resolve(),args.output.resolve())
    if args.archive:archive(args.output.resolve(),args.archive.resolve())
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()

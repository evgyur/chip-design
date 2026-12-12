#!/usr/bin/env python3
"""Package the complete original sphere application without reimplementing its engine.

Input must be a permitted private HTML snapshot. This tool does not license or
publish that source or its media. Output is connected, not an offline asset mirror.
"""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

SCRIPT = re.compile(r'<script\b(?P<attrs>[^>]*)>(?P<body>.*?)</script\s*>', re.I | re.S)
APP_MARKER = "const looks=JSON.parse($('#manifest').textContent)"


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def inspect(source):
    scripts = list(SCRIPT.finditer(source))
    apps = [s for s in scripts if APP_MARKER in s['body']]
    manifests = [s for s in scripts if re.search(r'\bid=[\"\']manifest[\"\']', s['attrs'])]
    if len(apps) != 1 or len(manifests) != 1:
        raise ValueError('Expected exactly one complete original application and manifest')
    app = apps[0]['body']
    for gate in ['function frameMap(', 'function illuminate(', "addEventListener('pointermove'", 'function moveCamera(', 'const surfaceData=', 'globePoint', 'function updateHover(']:
        if gate not in app:
            raise ValueError('Incomplete original engine: missing '+gate)
    records = json.loads(manifests[0]['body'])
    if not isinstance(records, list) or not records or len({r['id'] for r in records}) != len(records):
        raise ValueError('Invalid or duplicate original manifest entries')
    return {'app_sha256': digest(app), 'manifest_sha256': digest(manifests[0]['body']),
            'cards': len(records), 'styles_sha256': [digest(s) for s in re.findall(r'<style\b[^>]*>(.*?)</style\s*>', source, re.I | re.S)]}


def extract(source, asset_base):
    parts = urlsplit(asset_base)
    if parts.scheme != 'https' or not parts.netloc or parts.username or parts.password or parts.query or parts.fragment or not asset_base.endswith('/'):
        raise ValueError('asset-base must be a credential-free HTTPS directory ending in /')
    before = inspect(source)
    if re.search(r'<base\b', source, re.I):
        raise ValueError('Refusing to overwrite an existing base URL')
    # Cloudflare challenge bootstrap is delivery middleware, not sphere code.
    removed = 0
    def without_edge(match):
        nonlocal removed
        if 'window.__CF$cv$params' in match['body']:
            removed += 1
            return ''
        return match.group(0)
    result = SCRIPT.sub(without_edge, source)
    # Account-backed bookmarks belong to the source site, not the extracted file.
    # Select the original engine's existing browser-local bookmark mode.
    result = re.sub(r'(<html\b[^>]*?)\s+data-personal(?:\s*=\s*(?:"[^"]*"|\'[^\']*\'|[^\s>]+))?', r'\1', result, count=1, flags=re.I)
    result, count = re.subn(r'(<head\b[^>]*>)', lambda m: m[0]+'\n<base href="'+html.escape(asset_base, quote=True)+'">\n<!-- Complete original application, privately extracted. Media still loads from its original origin. -->', result, count=1, flags=re.I)
    if count != 1:
        raise ValueError('Missing HTML head')
    after = inspect(result)
    if before != after:
        raise ValueError('Original application, manifest or styles changed during packaging')
    return result, dict(before, asset_base=asset_base, edge_scripts_removed=removed,
                        whole_engine_unchanged=True, bookmarks='original browser-local mode; no source account API', media='original-origin; network required',
                        output_sha256=digest(result))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--asset-base', default='https://cpp-3d-styles.petergostev.chatgpt.site/')
    args = parser.parse_args()
    if args.output.resolve() == args.source.resolve():
        parser.error('Output must not overwrite the source snapshot')
    output, receipt = extract(args.source.read_text(encoding='utf-8'), args.asset_base)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output, encoding='utf-8')
    receipt_path = args.output.with_suffix('.receipt.json')
    receipt_path.write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(dict(receipt, output=str(args.output), receipt=str(receipt_path))))

if __name__ == '__main__':
    main()

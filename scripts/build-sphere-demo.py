#!/usr/bin/env python3
"""Build an offline sphere demo from the actual reusable module; stdlib only."""
import argparse
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def artwork(index):
    hue = (index * 47) % 360
    ink = f'hsl({hue},65%,64%)'
    dark = f'hsl({hue},42%,12%)'
    light = f'hsl({(hue+45)%360},85%,78%)'
    kind = index % 6
    if kind == 0:
        art = f'<circle cx="235" cy="70" r="37" fill="{light}"/><path d="M0 180L70 48 142 154 203 89 320 180Z" fill="{ink}"/><path d="M0 180L75 119 141 168 233 132 320 180" fill="{dark}"/>'
    elif kind == 1:
        art = ''.join(f'<ellipse cx="160" cy="95" rx="{120-i*15}" ry="{55-i*6}" fill="none" stroke="{light if i%2 else ink}" stroke-width="5" transform="rotate({i*11+index%30} 160 95)"/>' for i in range(7))
    elif kind == 2:
        art = ''.join(f'<rect x="{20+j*29}" y="{45+(j*17+index)%55}" width="22" height="130" rx="3" fill="{light if j%3==0 else ink}"/>' for j in range(10))
    elif kind == 3:
        art = f'<circle cx="160" cy="86" r="59" fill="url(#g)"/><ellipse cx="160" cy="94" rx="115" ry="19" fill="none" stroke="{light}" stroke-width="7" transform="rotate(-22 160 94)"/>'
    elif kind == 4:
        art = ''.join(f'<path d="M-30 {45+j*22} Q65 {j*22-20} 160 {45+j*22} T350 {45+j*22}" fill="none" stroke="{light if j%2 else ink}" stroke-width="13"/>' for j in range(7))
    else:
        art = ''.join(f'<rect x="{80+j*17}" y="{18+j*10}" width="{155-j*25}" height="{145-j*20}" rx="9" fill="none" stroke="{light if j%2 else ink}" stroke-width="6" transform="rotate({-22+j*11} 160 90)"/>' for j in range(6))
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="320" height="180" viewBox="0 0 320 180"><defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="{light}"/><stop offset="1" stop-color="{ink}"/></linearGradient><radialGradient id="b"><stop stop-color="hsl({hue},28%,24%)"/><stop offset="1" stop-color="{dark}"/></radialGradient></defs><rect width="320" height="180" fill="url(#b)"/>{art}</svg>'
    return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()

def build(output, count=360):
    if not 0 <= count <= 640:
        raise ValueError('count must be between 0 and 640')
    names = ['Alpine light', 'Orbital study', 'Night skyline', 'Saturn rings', 'Tidal motion', 'Folded space']
    items = [{'title': f'{names[i%6]} / {i+1:03}', 'image': artwork(i%48)} for i in range(count)]
    css = (ROOT / 'templates/media-sphere.css').read_text()
    js = (ROOT / 'templates/media-sphere.js').read_text()
    license_text = (ROOT / 'templates/media-sphere.LICENSE').read_text()
    page = f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Media Sphere — Design mode</title>
<!-- Original demo and module: MIT. Visual reference: https://cpp-3d-styles.petergostev.chatgpt.site/ . Not a source clone. All demo artwork is procedural. -->
<!-- {license_text} -->
<style>body{{margin:0;background:#09090b;color:#f7f5ef;font-family:system-ui,sans-serif}}header{{padding:22px 30px 0;display:flex;justify-content:space-between;align-items:baseline;gap:15px}}h1{{font-size:22px;font-weight:600;letter-spacing:-.7px;margin:0}}header p{{color:#aaaab5;font-size:12px;margin:0}}@media(max-width:600px){{header{{padding:18px 18px 0;display:block}}header p{{margin-top:5px}}h1{{font-size:20px}}}}{css}</style>
<header><h1>Media Sphere <span style="color:#ffdb86">/design</span></h1><p>{count} original demo cards · Offline · No dependencies</p></header>
<main id="demo"></main><script>{js}</script><script>
const demoItems={json.dumps(items)};
window.sphere=MediaSphere.mount(document.getElementById('demo'),demoItems,{{label:'Interactive spherical media gallery'}});
</script></html>'''
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(page)
    print(json.dumps({'output': str(output), 'cards': count, 'bytes': output.stat().st_size}))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--count', type=int, default=360)
    args = parser.parse_args()
    build(args.output, args.count)

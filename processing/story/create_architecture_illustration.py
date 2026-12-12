"""Adapt the original OceanStream platform SVG for the Munkholmen installation.

Run with fontTools, numpy and xarray, then render with rsvg-convert. GILL_SANS_FONTS names
the folder with the licensed Gill Sans webfonts, which aren't in this repository.
The production SVG outlines new Gill Sans labels; the editable copy retains text.
Unchanged panels, icons, connectors and seabed paths come from the original SVG.
"""
from copy import deepcopy
import csv
import hashlib
import json
import math
import os
from pathlib import Path
from xml.etree import ElementTree as ET

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
import numpy as np
import xarray as xr

ROOT = Path(__file__).resolve().parents[2]
REFERENCE = ROOT / 'docs/blog/illustrations/oceanstream-platform-reference.svg'
OUTPUT = ROOT / 'site/assets/illustrations'
FONTS = Path(os.environ['GILL_SANS_FONTS'])
NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
SOURCE = list(ET.parse(REFERENCE).getroot())
REGULAR = TTFont(FONTS / 'gill_sans-webfont.woff')
BOLD = TTFont(FONTS / 'gill_sans_bold-webfont.woff')


def current_summary():
    """Derive the illustrated east-west current components from the project data."""
    relative = 'adcp/munkholmen_adcp_currents_5min.nc'
    source = ROOT / 'outputs' / relative
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    with (ROOT / 'outputs/MANIFEST.csv').open() as handle:
        expected = next(row['sha256'] for row in csv.DictReader(handle) if row['path'] == relative)
    assert digest == expected, 'ADCP source differs from the published manifest'
    with xr.open_dataset(source) as ds:
        cells = []
        for target in [24.2, 44.2]:
            i = int(np.abs(ds.depth.values - target).argmin())
            assert not bool(ds.sidelobe_contaminated.values[i])
            u, v = ds.east_velocity.values[:, i], ds.north_velocity.values[:, i]
            valid = np.isfinite(u) & np.isfinite(v)
            cells.append({
                'depth_m': float(ds.depth.values[i]),
                'valid_profiles': int(valid.sum()),
                'total_profiles': int(ds.sizes['time']),
                'median_east_velocity_m_s': float(np.median(u[valid])),
                'median_north_velocity_m_s': float(np.median(v[valid])),
                'median_horizontal_speed_m_s': float(np.median(np.hypot(u[valid], v[valid]))),
            })
        result = {
            'source': f'outputs/{relative}', 'source_sha256': digest,
            'start_utc': np.datetime_as_string(ds.time.values[0], unit='s'),
            'end_utc': np.datetime_as_string(ds.time.values[-1], unit='s'),
            'method': 'Per-cell median eastward velocity, requiring finite eastward and northward components and excluding instrument-flagged sidelobe cells; no gap filling or additional velocity QC.',
            'arrow_encoding': 'Equal-size groups of curved streamlines indicate westward direction only. Labels give the median westward component, not median total horizontal speed. Streamline shapes and placement are illustrative.',
            'cells': cells,
        }
    destination = ROOT / 'site/assets/data/illustration-currents.json'
    destination.write_text(json.dumps(result, indent=2) + '\n')
    return result


def element(tag, **attrs):
    return ET.Element(f'{{{NS}}}{tag}', {k.replace('_', '-'): str(v) for k, v in attrs.items()})


def path(d, **attrs):
    return element('path', d=d, **attrs)


def fragment(markup):
    return ET.fromstring(f'<g xmlns="{NS}">{markup}</g>')


def label(root, text, x, y, size=16, fill='white', bold=False, anchor='start', outline=True):
    size = max(size, 16)
    font = BOLD if bold else REGULAR
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    scale = size / font['head'].unitsPerEm
    names = [cmap[ord(c)] for c in text]
    width = sum(glyphs[n].width for n in names) * scale
    start = x - (width / 2 if anchor == 'middle' else width if anchor == 'end' else 0)
    if not outline:
        node = element('text', x=x, y=y, fill=fill, font_family='Gill Sans',
                       font_size=size, font_weight='bold' if bold else 'normal', text_anchor=anchor)
        node.text = text
    else:
        pen = SVGPathPen(glyphs)
        advance = 0
        for name in names:
            glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, start + advance * scale, y)))
            advance += glyphs[name].width
        node = element('g', aria_label=text)
        node.append(path(pen.getCommands(), fill=fill))
    root.append(node)


def create(currents, outline=True):
    svg = element('svg', width=1503, height=917, viewBox='265 -24 1503 917', fill='none',
                  role='img', aria_labelledby='architecture-title architecture-description')
    title = element('title', id='architecture-title')
    title.text = 'Munkholmen: from the transducer to edge and cloud processing'
    description = element('desc', id='architecture-description')
    description.text = ('A downward-facing 38 and 200 kHz transducer in the Munkholmen buoy moonpool connects '
                        'to an EK80 WBT Mini controlled by a Windows mini-PC. Ethernet carries recordings '
                        'to the onboard Syslogic RPC RS A4NX with an Orin NX, 16 GB RAM and 2 TB storage. '
                        'Two of the Nortek Signature100 four inclined current beams are shown as fine lines, '
                        'alongside its separate vertical echosounder. '
                        'Observed median westward velocity components were 3.9 cm/s at 24.2 m and '
                        '0.7 cm/s at 44.2 m during 10–13 April 2026. Cloud processing '
                        'supports review, a STAC catalogue and Zarr datasets.')
    svg.extend([title, description, element('rect', x=265, y=-24, width=1503, height=917, fill='#03101B')])
    metadata = element('metadata', id='illustration-provenance')
    metadata.text = json.dumps({
        'adcp_geometry_source': 'https://www.nortekgroup.com/products/signature100',
        'geometry_checked': '2026-11-03',
        'deployed_vertical_echo_frequencies_source': 'metadata/dataset_README.md',
        'current_summary': 'site/assets/data/illustration-currents.json',
        'current_source_sha256': currents['source_sha256'],
        'biology': 'Illustrative fish and plankton symbols; no species identification or abundance inference.',
        'beam_projection': 'Two of four 20-degree current beams shown as fine lines in the image plane; vertical echosounder shown as a third line. Rear beams and range cells omitted from the drawing.',
    })
    svg.append(metadata)
    svg.append(deepcopy(SOURCE[115]))  # Original icon clipping paths.

    # Exact original paths: routes, water panel, terrain, edge and cloud panels,
    # numbered badges, white pictograms and arrowheads.
    keep = [0, 2, 3, 16, 17, 18, 31, 32, 35, 50, 51,
            55, 56, 60, 61, 62, 63, 64, 65, 66, 67, 68, 71, 72, 74, 75, 80,
            82, 83, 84, 85, 86, 87, 88, 89, 97, 98, 99, 100,
            101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 114]
    for index in keep:
        svg.append(deepcopy(SOURCE[index]))
    adcp_route = path('M375 218V226Q375 246 395 246H459Q479 246 479 266V431Q479 447 495 447H568Q580 447 580 459V493',
                      stroke='#6EF2FC', stroke_dasharray='5 5')
    adcp_route.set('class', 'animatedLine')
    svg.append(adcp_route)

    # EK80 biology symbols are illustrative, not detections or a classified layer.
    svg.append(path('M515 504L462 775H568Z', fill='#17405A', fill_opacity='.65'))
    biology = element('g', id='marine-life', opacity='.32', aria_label='Fish and plankton')
    for x, y, scale, reverse in [(511, 631, .65, False), (518, 722, .75, True)]:
        fish = element('g', transform=f'translate({x} {y}) scale({-scale if reverse else scale} {scale})')
        fish.append(path('M-7 0Q-1 -5 6 0Q-1 5 -7 0L-12 4V-4Z', fill='#A3BCCB'))
        biology.append(fish)
    for x, y, radius in [(514, 579, .8), (520, 604, .7), (504, 653, .9),
                         (519, 677, .8), (496, 704, .8), (538, 739, .7), (509, 754, .9)]:
        biology.append(element('circle', cx=x, cy=y, r=radius, fill='#A3BCCB'))
    svg.append(biology)

    # Show two of the four inclined beams and the vertical echosounder with
    # single fine strokes. Their geometry remains schematic.
    adcp_beams = element('g', id='adcp-beams', opacity='.5')
    dx = math.tan(math.radians(20)) * 283
    left, right = 574 - dx, 586 + dx
    adcp_beams.append(path(f'M574 510L{left:.2f} 793M586 510L{right:.2f} 793',
                           stroke='#79C7FF', stroke_width='.9'))
    svg.append(adcp_beams)
    echo = element('g', id='adcp-vertical-echosounder')
    echo.append(path('M580 510V793', stroke='#79C7FF', stroke_width='.8', stroke_opacity='.3'))
    svg.append(echo)
    svg.append(path('M603 483H921', stroke='#79C7FF', stroke_dasharray='2 2'))

    # The same acquisition card, with room for its Windows controller line.
    svg.append(element('rect', x=661, y=289, width=199, height=97, rx=12, fill='#0B2337'))
    for index in [58, 59, 70]:
        svg.append(deepcopy(SOURCE[index]))
    label(svg, 'EK80 WBT Mini', 732, 325, 14, bold=True, outline=outline)
    label(svg, 'Windows mini-PC', 760.5, 366, 13, anchor='middle', outline=outline)

    # Flat buoy silhouette with one roof rail, a door outline and a small turbine.
    buoy = fragment('''
      <g id="munkholmen-buoy">
        <path d="M513 376V408" stroke="#D5DBFC" stroke-width="2"/>
        <path d="M513 376L509 354H513L516 376Z M513 376L495 389L493 386L511 374Z M513 376L533 387L531 390L512 380Z" fill="#FDFDFD"/>
        <circle cx="513" cy="377" r="3" fill="#79C7FF"/>
        <path d="M502 408V396H578V408" stroke="#E4B94C" stroke-width="2" fill="none"/>
        <rect x="508" y="409" width="64" height="58" rx="2" fill="#E4B94C"/>
        <path d="M526 426H550V464H526Z" fill="none" stroke="#9C7934" stroke-width="1.2"/>
        <path d="M484 470Q540 455 596 470V482Q540 496 484 482Z" fill="#E4B94C"/>
        <path d="M484 470Q540 482 596 470Q540 455 484 470Z" fill="#F4DE9E"/>
        <path d="M508 473H522V486H508Z M573 473H587V486H573Z" fill="#03101B"/>
      </g>
      <g id="ek80-transducer">
        <path d="M515 483V494" stroke="#79C7FF" stroke-width="2"/>
        <rect x="508" y="494" width="14" height="8" fill="#79C7FF" stroke="#03101B" stroke-width="1.5"/>
        <path d="M509 502H521" stroke="white" stroke-width="1.5"/>
      </g>
      <g id="adcp-instrument">
        <path d="M580 483V493" stroke="#79C7FF" stroke-width="2"/>
        <rect x="572" y="493" width="16" height="15" rx="2" fill="#A3BCCB"/>
        <path d="M574 508H586" stroke="#79C7FF" stroke-width="2"/>
      </g>
      <path d="M477 483Q482 478 487 483T507 483T527 483T547 483T567 483T587 483T607 483"
            stroke="#79C7FF" stroke-width="2" fill="none"/>
      <path d="M515 493V454H580Q596 454 596 438V413" stroke="#6EF2FC" stroke-dasharray="5 5" fill="none" class="animatedLineReverse"/>
      <circle cx="580" cy="493" r="2" fill="#6EF2FC"/>
    ''')
    svg.append(buoy)

    # One hardware card with a larger device pictogram and a clear brand/model hierarchy.
    svg.append(element('rect', id='edge-hardware-card', x=351, y=86, width=254, height=106, rx=12,
                       fill='#03101B', stroke='#2F667A', stroke_width='.8'))
    svg.append(fragment('''
      <g id="edge-device-icon" transform="translate(369 112) scale(1.7) translate(-365 -126)"
         stroke="white" stroke-width="1.3" stroke-linejoin="round" fill="none">
        <rect x="365" y="126" width="27" height="20" rx="2"/>
        <path d="M369 129L376 136L369 143M374 129L381 136L374 143M379 129L386 136L379 143"/>
        <path d="M392 130H396M392 136H396M392 142H396"/>
      </g>
    '''))
    label(svg, 'Syslogic', 438, 123, 18, bold=True, outline=outline)
    label(svg, 'RPC RS A4NX', 438, 145, 14, outline=outline)
    label(svg, 'Orin NX · 16 GB · 2 TB NVMe', 478, 175, 12, fill='#C4D6E0', anchor='middle', outline=outline)

    # Keep labels short and in the original typeface, sizes and positions.
    label(svg, 'Remote access', 964, 32, 16, fill='#6EF2FC', outline=outline)
    label(svg, 'ADCP data', 380, 260, 14, fill='#6EF2FC', outline=outline)
    label(svg, 'Munkholmen', 375, 368, 16, fill='#6EF2FC', anchor='middle', outline=outline)
    label(svg, 'observatory', 375, 391, 16, fill='#6EF2FC', anchor='middle', outline=outline)
    label(svg, 'EK80', 470, 548, 16, anchor='end', outline=outline)
    label(svg, '38 / 200 kHz', 470, 567, 12, fill='#A3BCCB', anchor='end', outline=outline)
    label(svg, 'ADCP', 625, 548, 16, outline=outline)
    label(svg, 'Signature100', 625, 567, 12, fill='#A3BCCB', outline=outline)
    label(svg, '~74 m to seabed', 880, 823, 12, fill='#A3BCCB', anchor='end', outline=outline)

    # Three gently curved streamlines suggest flowing water at each depth.
    # The central arrow gives direction; the labels carry the measured values.
    label(svg, 'Median westward component', 690, 625, 13, fill='#A3BCCB', outline=outline)
    arrows = element('g', id='observed-currents')
    for cell, arrow_y in zip(currents['cells'], [664, 728]):
        u_cm_s = cell['median_east_velocity_m_s'] * 100
        assert u_cm_s < 0, 'Current arrow labels must be reviewed if the direction changes'
        speed = abs(u_cm_s)
        text = f"{cell['depth_m']:.1f} m · {speed:.1f} cm/s"
        label(svg, text, 754, arrow_y+4, 14, fill='#C4D6E0', outline=outline)
        arrows.append(path(f'M730 {arrow_y-10}C715 {arrow_y-16} 703 {arrow_y-4} 686 {arrow_y-10}',
                           stroke='#79C7FF', stroke_opacity='.4', stroke_width='.9', stroke_linecap='round'))
        arrows.append(path(f'M738 {arrow_y}C718 {arrow_y-7} 699 {arrow_y+7} 676 {arrow_y}',
                           stroke='#79C7FF', stroke_opacity='.85', stroke_width='1.2', stroke_linecap='round'))
        arrows.append(path(f'M682 {arrow_y-3}L676 {arrow_y}L680 {arrow_y+5}',
                           stroke='#79C7FF', stroke_opacity='.85', stroke_width='1.2', stroke_linecap='round', stroke_linejoin='round'))
        arrows.append(path(f'M735 {arrow_y+10}C716 {arrow_y+4} 702 {arrow_y+16} 683 {arrow_y+10}',
                           stroke='#79C7FF', stroke_opacity='.4', stroke_width='.9', stroke_linecap='round'))
    svg.append(arrows)
    label(svg, '10–13 April 2026', 690, 780, 11, fill='#A3BCCB', outline=outline)

    label(svg, 'OceanStream cloud', 1465, 153, 16, bold=True, outline=outline)
    label(svg, 'Data processing', 1477, 340, 16, bold=True, outline=outline)
    label(svg, 'STAC catalogue', 1421.5, 627, 12, anchor='middle', outline=outline)
    label(svg, 'Zarr datasets', 1599.5, 627, 12, anchor='middle', outline=outline)

    return svg


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    currents = current_summary()
    for outline, suffix in [(True, ''), (False, '-editable')]:
        destination = OUTPUT / f'munkholmen-edge-to-cloud{suffix}.svg'
        ET.ElementTree(create(currents, outline)).write(destination, encoding='unicode', xml_declaration=True)
        print(destination)


if __name__ == '__main__':
    main()

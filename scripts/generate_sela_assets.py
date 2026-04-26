from pathlib import Path
import math

OUT = Path('static/images/sela')
OUT.mkdir(parents=True, exist_ok=True)

PALETTES = {
    'night-resin': {
        'bg1': '#15161c', 'bg2': '#2e1f1a', 'bg3': '#7a5338', 'liquid': '#8d4f29', 'glass': '#f8f2ea', 'accent': '#f0b37a', 'ink': '#f4eee6'
    },
    'citrus-veil': {
        'bg1': '#f1eee4', 'bg2': '#d7d9be', 'bg3': '#f4d368', 'liquid': '#dfb647', 'glass': '#fffaf1', 'accent': '#82956f', 'ink': '#212018'
    },
    'velvet-iris': {
        'bg1': '#efe5e7', 'bg2': '#caa4b5', 'bg3': '#6f445c', 'liquid': '#7b4d67', 'glass': '#fff8f7', 'accent': '#af8094', 'ink': '#2a1d22'
    },
    'cedar-mist': {
        'bg1': '#ebe7df', 'bg2': '#b6b8a4', 'bg3': '#7f6f59', 'liquid': '#7c6343', 'glass': '#fbf8f2', 'accent': '#6e7b69', 'ink': '#241f19'
    },
    'rose-static': {
        'bg1': '#f6e9e7', 'bg2': '#e1b3ab', 'bg3': '#b65d58', 'liquid': '#b24f49', 'glass': '#fff8f5', 'accent': '#d78a7a', 'ink': '#2f1918'
    },
    'linen-haze': {
        'bg1': '#f3f0ea', 'bg2': '#dad5cc', 'bg3': '#8c877f', 'liquid': '#b9ab96', 'glass': '#fffdf9', 'accent': '#c7b9a3', 'ink': '#23211d'
    }
}

SCENTS = [
    ('night-resin', 'Night Resin', ['amber', 'oud', 'black tea']),
    ('citrus-veil', 'Citrus Veil', ['bergamot', 'neroli', 'musk']),
    ('velvet-iris', 'Velvet Iris', ['iris', 'pear', 'suede']),
    ('cedar-mist', 'Cedar Mist', ['cedar', 'sage', 'mist']),
    ('rose-static', 'Rose Static', ['rose', 'pink pepper', 'skin musk']),
    ('linen-haze', 'Linen Haze', ['linen', 'fig leaf', 'white woods'])
]


def svg_header(width=1600, height=2000):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">'


def defs(p):
    return f'''
    <defs>
      <linearGradient id="bg" x1="150" y1="120" x2="1400" y2="1820" gradientUnits="userSpaceOnUse">
        <stop offset="0" stop-color="{p['bg1']}"/>
        <stop offset="0.56" stop-color="{p['bg2']}"/>
        <stop offset="1" stop-color="{p['bg3']}"/>
      </linearGradient>
      <radialGradient id="orbA" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(340 320) rotate(35) scale(620 520)">
        <stop stop-color="white" stop-opacity="0.58"/>
        <stop offset="1" stop-color="white" stop-opacity="0"/>
      </radialGradient>
      <radialGradient id="orbB" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1180 540) rotate(120) scale(660 560)">
        <stop stop-color="{p['accent']}" stop-opacity="0.54"/>
        <stop offset="1" stop-color="{p['accent']}" stop-opacity="0"/>
      </radialGradient>
      <linearGradient id="glass" x1="620" y1="460" x2="980" y2="1600" gradientUnits="userSpaceOnUse">
        <stop offset="0" stop-color="white" stop-opacity="0.88"/>
        <stop offset="0.5" stop-color="white" stop-opacity="0.38"/>
        <stop offset="1" stop-color="white" stop-opacity="0.18"/>
      </linearGradient>
      <linearGradient id="liquid" x1="640" y1="1120" x2="1010" y2="1530" gradientUnits="userSpaceOnUse">
        <stop stop-color="{p['liquid']}" stop-opacity="0.92"/>
        <stop offset="1" stop-color="{p['liquid']}" stop-opacity="0.55"/>
      </linearGradient>
      <filter id="softBlur" x="-20%" y="-20%" width="140%" height="140%">
        <feGaussianBlur stdDeviation="48"/>
      </filter>
      <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
        <feDropShadow dx="0" dy="24" stdDeviation="34" flood-color="#000" flood-opacity="0.18"/>
      </filter>
      <filter id="smallShadow" x="-20%" y="-20%" width="140%" height="140%">
        <feDropShadow dx="0" dy="12" stdDeviation="20" flood-color="#000" flood-opacity="0.14"/>
      </filter>
    </defs>
    '''


def background(p):
    return f'''
    <rect width="1600" height="2000" fill="url(#bg)"/>
    <circle cx="330" cy="330" r="520" fill="url(#orbA)"/>
    <circle cx="1220" cy="520" r="560" fill="url(#orbB)"/>
    <ellipse cx="800" cy="1670" rx="530" ry="90" fill="#000" opacity="0.10" filter="url(#softBlur)"/>
    '''


def sparkle_field(p, seed):
    bits = []
    for i in range(12):
        angle = (seed * 37 + i * 29) % 360
        radius = 420 + (i % 4) * 56
        x = 800 + math.cos(math.radians(angle)) * radius
        y = 980 + math.sin(math.radians(angle)) * (radius * 0.72)
        size = 6 + (i % 3) * 3
        opacity = 0.18 + (i % 4) * 0.05
        bits.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size}" fill="{p["glass"]}" opacity="{opacity:.2f}"/>')
    return '\n'.join(bits)


def bottle(label, notes, p, x=800, y=1090, scale=1.0, tilt=0, label_mode='full'):
    w = 350 * scale
    h = 980 * scale
    rx = 96 * scale
    x0 = x - w / 2
    y0 = y - h / 2
    cap_w = 154 * scale
    cap_h = 170 * scale
    cap_x = x - cap_w / 2
    cap_y = y0 - 70 * scale
    liquid_y = y0 + h * 0.54
    text_color = p['ink']
    note_line = '  '.join(notes)
    scent_font = 54 * scale
    return f'''
    <g transform="rotate({tilt} {x} {y})" filter="url(#shadow)">
      <rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{rx}" fill="url(#glass)" stroke="rgba(255,255,255,0.72)" stroke-width="3"/>
      <rect x="{x0 + 18 * scale}" y="{liquid_y}" width="{w - 36 * scale}" height="{(y0 + h) - liquid_y - 18 * scale}" rx="{rx * 0.72}" fill="url(#liquid)" opacity="0.98"/>
      <rect x="{cap_x}" y="{cap_y}" width="{cap_w}" height="{cap_h}" rx="{34 * scale}" fill="#1f1c1b"/>
      <rect x="{cap_x + 24 * scale}" y="{cap_y + 18 * scale}" width="{cap_w - 48 * scale}" height="{24 * scale}" rx="{12 * scale}" fill="white" opacity="0.08"/>
      <rect x="{x0 + 42 * scale}" y="{y0 + 260 * scale}" width="{w - 84 * scale}" height="{292 * scale}" rx="{24 * scale}" fill="rgba(255,248,240,0.78)" stroke="rgba(255,255,255,0.28)" stroke-width="2"/>
      <text x="{x}" y="{y0 + 334 * scale}" text-anchor="middle" font-size="{24 * scale}" letter-spacing="7" font-family="'Plus Jakarta Sans', Arial, sans-serif" fill="{text_color}" opacity="0.72">SELA ATELIER</text>
      <text x="{x}" y="{y0 + 430 * scale}" text-anchor="middle" font-size="{scent_font}" font-family="'Cormorant Garamond', Georgia, serif" fill="{text_color}">{label}</text>
      {f'<text x="{x}" y="{y0 + 486 * scale}" text-anchor="middle" font-size="{18 * scale}" letter-spacing="5" font-family="\'Plus Jakarta Sans\', Arial, sans-serif" fill="{text_color}" opacity="0.72">EAU DE PARFUM</text>' if label_mode == 'full' else ''}
      {f'<text x="{x}" y="{y0 + 522 * scale}" text-anchor="middle" font-size="{18 * scale}" letter-spacing="2" font-family="\'Plus Jakarta Sans\', Arial, sans-serif" fill="{text_color}" opacity="0.68">{note_line.upper()}</text>' if label_mode == 'full' else ''}
      <path d="M{x0 + 34 * scale} {y0 + 140 * scale}C{x0 + 120 * scale} {y0 + 48 * scale} {x0 + 250 * scale} {y0 + 42 * scale} {x0 + 326 * scale} {y0 + 124 * scale}" stroke="white" stroke-opacity="0.36" stroke-width="10" stroke-linecap="round"/>
    </g>
    '''


def decorative_petals(p, seed):
    shapes = []
    for i in range(7):
        angle = seed * 18 + i * 360 / 7
        x = 250 + i * 160
        y = 1380 + (i % 2) * 120
        rx = 120 + (i % 3) * 16
        ry = 54 + (i % 2) * 12
        rotate = angle
        opacity = 0.12 + (i % 3) * 0.05
        shapes.append(
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rotate} {x} {y})" fill="{p["glass"]}" opacity="{opacity:.2f}"/>'
        )
    return '\n'.join(shapes)


def scene_single(key, label, notes, mode='product'):
    p = PALETTES[key]
    pieces = [svg_header(), defs(p), background(p)]
    if mode == 'product':
        pieces.append(decorative_petals(p, len(label)))
        pieces.append(sparkle_field(p, len(label) * 3))
        pieces.append(bottle(label, notes, p))
    elif mode == 'hero':
        pieces.append('<rect x="170" y="1340" width="1260" height="260" rx="68" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.18)" stroke-width="2"/>')
        pieces.append(bottle(label, notes, p, x=890, y=1010, scale=1.08, tilt=-6))
        pieces.append(f'<text x="190" y="1540" font-size="152" font-family="\'Cormorant Garamond\', Georgia, serif" fill="{p["ink"]}">SELA</text>')
        pieces.append(f'<text x="194" y="1632" font-size="32" letter-spacing="12" font-family="\'Plus Jakarta Sans\', Arial, sans-serif" fill="{p["ink"]}" opacity="0.66">ATELIER FRAGRANCE</text>')
        pieces.append(sparkle_field(p, 12))
    elif mode == 'macro':
        pieces.append(bottle(label, notes, p, x=920, y=1040, scale=1.36, tilt=-11, label_mode='minimal'))
        pieces.append(f'<rect x="120" y="152" width="420" height="420" rx="210" fill="{p["accent"]}" opacity="0.18" filter="url(#softBlur)"/>')
        pieces.append(f'<rect x="1040" y="1440" width="360" height="360" rx="180" fill="{p["glass"]}" opacity="0.18" filter="url(#softBlur)"/>')
    pieces.append('</svg>')
    return ''.join(pieces)


def scene_duo(primary, secondary, filename, overlap=84):
    pk, plabel, pnotes = primary
    sk, slabel, snotes = secondary
    p = PALETTES[pk]
    s = PALETTES[sk]
    svg = [svg_header(), defs(p)]
    svg.append(f'<rect width="1600" height="2000" fill="url(#bg)"/>')
    svg.append(f'<circle cx="1180" cy="450" r="620" fill="{s["accent"]}" opacity="0.30" filter="url(#softBlur)"/>')
    svg.append(f'<circle cx="460" cy="1420" r="540" fill="{p["glass"]}" opacity="0.16" filter="url(#softBlur)"/>')
    svg.append('<ellipse cx="850" cy="1690" rx="590" ry="96" fill="#000" opacity="0.12" filter="url(#softBlur)"/>')
    svg.append(bottle(plabel, pnotes, p, x=670, y=1070, scale=0.98, tilt=-8))
    svg.append(bottle(slabel, snotes, s, x=990, y=1080, scale=0.94, tilt=7))
    svg.append(sparkle_field(p, overlap))
    svg.append('</svg>')
    (OUT / filename).write_text(''.join(svg))


def scene_trio(items, filename):
    base = PALETTES[items[0][0]]
    svg = [svg_header(), defs(base), background(base)]
    positions = [(520, 1090, -10, 0.84), (830, 1030, 0, 1.0), (1135, 1090, 10, 0.84)]
    for item, pos in zip(items, positions):
        key, label, notes = item
        p = PALETTES[key]
        x, y, tilt, scale = pos
        svg.append(bottle(label, notes, p, x=x, y=y, scale=scale, tilt=tilt))
    svg.append(sparkle_field(base, 21))
    svg.append('</svg>')
    (OUT / filename).write_text(''.join(svg))


# Product and hero assets
for key, label, notes in SCENTS:
    (OUT / f'{key}.svg').write_text(scene_single(key, label, notes, mode='product'))

(OUT / 'hero-night-resin.svg').write_text(scene_single('night-resin', 'Night Resin', ['amber', 'oud', 'black tea'], mode='hero'))
(OUT / 'macro-velvet-iris.svg').write_text(scene_single('velvet-iris', 'Velvet Iris', ['iris', 'pear', 'suede'], mode='macro'))
(OUT / 'macro-citrus-veil.svg').write_text(scene_single('citrus-veil', 'Citrus Veil', ['bergamot', 'neroli', 'musk'], mode='macro'))
scene_duo(SCENTS[0], SCENTS[2], 'campaign-duo.svg')
scene_duo(SCENTS[1], SCENTS[4], 'campaign-balance.svg', overlap=31)
scene_trio([SCENTS[5], SCENTS[3], SCENTS[1]], 'campaign-trio.svg')

# Favicon / mark
(OUT / 'mark-sela.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" fill="none"><rect width="256" height="256" rx="64" fill="#18161A"/><path d="M62 170C62 118 193 127 193 86C193 67 177 56 151 56C124 56 98 67 78 92" stroke="#F0E6D8" stroke-width="18" stroke-linecap="round"/><path d="M191 89C191 141 63 130 63 171C63 191 79 201 106 201C134 201 160 188 179 162" stroke="#C28C5E" stroke-width="18" stroke-linecap="round"/></svg>''')

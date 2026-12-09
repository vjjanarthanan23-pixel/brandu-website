from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import subprocess
f = TTFont('/root/.fonts/BricolageGrotesque-ExtraBold.ttf')
upm = f['head'].unitsPerEm; gs = f.getGlyphSet(); cmap = f.getBestCmap(); hmtx = f['hmtx']
def word(text, size, x0, base, track=-0.045):
    s = size / upm; x = x0; paths = []
    for ch in text:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, base)))
        paths.append(pen.getCommands()); x += hmtx[g][0] * s + track * size
    return ' '.join(paths), x
def mark(cx, cy, d, ink='#0E0E10', lime='#D4FF3A'):
    k = d / 100; ox, oy = cx - d/2, cy - d/2
    t = lambda x, y: f'{ox + x*k:.2f} {oy + y*k:.2f}'
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{d/2:.2f}" fill="{lime}"/>'
            f'<path d="M{t(30,38)} V{oy+58*k:.2f} A{20*k:.2f} {20*k:.2f} 0 0 0 {t(70,58)} V{oy+34*k:.2f}" fill="none" stroke="{ink}" stroke-width="{18*k:.2f}"/>'
            f'<path d="M{t(49,36)} L{t(70,8)} L{t(91,36)} Z" fill="{ink}"/>')
def lockup(size, x0, base, text_fill):
    d, end = word('Brand', size, x0, base)
    dia = 0.95*size; cx = end + 0.06*size + dia/2; cy = base + 0.13*size - dia/2
    return f'<path d="{d}" fill="{text_fill}"/>' + mark(cx, cy, dia), cx + dia/2
# logo.svg (dark text, transparent)
body, w = lockup(200, 10, 200, '#0E0E10')
open('/home/claude/brandu-website/site/assets/logo.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w+14:.0f} 240">{body}</svg>')
body, w = lockup(200, 10, 200, '#FFFFFF')
open('/home/claude/brandu-website/site/assets/logo-white.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w+14:.0f} 240">{body}</svg>')
# favicon
fav = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#0E0E10"/>' + mark(50, 54, 74) + '</svg>'
open('/home/claude/brandu-website/site/favicon.svg','w').write(fav)
open('/tmp/apple.svg','w').write(fav.replace('rx="22"','rx="0"'))
# og image 1200x630
body, w = lockup(150, 0, 0, '#FFFFFF')
og = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="#0E0E10"/>
<g transform="translate(80 230)">{body}</g>
<text x="80" y="370" font-family="Bricolage Grotesque ExtraBold" font-size="62" fill="#FFFFFF" letter-spacing="-2">Websites that bring you</text>
<rect x="74" y="398" width="352" height="78" rx="14" fill="#D4FF3A"/>
<text x="88" y="458" font-family="Bricolage Grotesque ExtraBold" font-size="62" fill="#0E0E10" letter-spacing="-2">customers.</text>
<text x="80" y="560" font-family="Plus Jakarta Sans SemiBold" font-size="26" fill="#C9C9C0">Websites · E-commerce · SEO · AEO · GEO · Apps &amp; CRM  —  brandu.co.in</text>
</svg>'''
open('/tmp/og.svg','w').write(og)
subprocess.run(['rsvg-convert','-w','1200','-h','630','/tmp/og.svg','-o','/home/claude/brandu-website/site/assets/og.png'],check=True)
subprocess.run(['rsvg-convert','-w','180','-h','180','/tmp/apple.svg','-o','/home/claude/brandu-website/site/assets/apple-touch-icon.png'],check=True)
subprocess.run(['rsvg-convert','-w','1000','/home/claude/brandu-website/site/assets/logo.svg','-o','/tmp/logo-check.png'],check=True)
print('ok', w)

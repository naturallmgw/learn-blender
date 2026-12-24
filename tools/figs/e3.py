# e3-data.json comes from e3-sample.py, run in Blender: each texture's output rendered on a plane.
from svg import *
import json, os, zlib, struct, base64

def png_grey(grid):
    R = len(grid)
    raw = b''.join(b'\x00' + bytes(int(255 * v) for v in row) for row in grid)
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', R, R, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    return base64.b64encode(data).decode()
D = json.load(open(os.path.join(os.path.dirname(__file__), 'e3-data.json')))
f = Fig(900, 300)
f.text(20, 28, 'The procedural textures, as Blender draws their output (contrast stretched)', size=15, weight=700, mono=False)
names = [('ShaderNodeTexNoise', 'Noise', 'clouds, dirt, variation'), ('ShaderNodeTexVoronoi', 'Voronoi', 'cells, stones, scales'),
         ('ShaderNodeTexWave', 'Wave', 'wood, stripes, ripples'), ('ShaderNodeTexGradient', 'Gradient', 'fades, masks'),
         ('ShaderNodeTexMagic', 'Magic', 'psychedelic, fabric'), ('ShaderNodeTexBrick', 'Brick', 'bricks, tiles, panels')]
S = 126
for i, (k, n, sub) in enumerate(names):
    x0, y0 = 25 + i * 146, 56
    f.add(f'<image x="{x0}" y="{y0}" width="{S}" height="{S}" href="data:image/png;base64,{png_grey(D[k])}"/>')
    f.rect(x0, y0, S, S, fill='none', stroke='line', r=0)
    f.text(x0, y0 + S + 22, n, size=13.5, weight=700)
    f.text(x0, y0 + S + 40, sub, size=11, fill='mute', mono=False)
f.text(25, 286, 'Each one outputs 0 to 1 per point. A Color Ramp, Math or Map Range turns that into colour, roughness or bump.', size=11.5, fill='mute', mono=False)
f.save('e3-textures')

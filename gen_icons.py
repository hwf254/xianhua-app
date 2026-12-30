"""產生 PWA 圖示（只用標準函式庫）：深底 + 一顆暖金色的光點。"""
import struct, zlib, math, os

def make_png(size):
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    cx = cy = size / 2
    r = size * 0.22
    bg = (11, 15, 20); gold = (217, 180, 106)
    rows = []
    for y in range(size):
        row = [0]
        for x in range(size):
            d = math.hypot(x - cx, y - cy)
            a = 0.0
            if d < r * 2.6:
                a = (1 - d / (r * 2.6)) ** 2 * 0.5      # 光暈
            if d < r:
                a = max(a, 0.85 - (d / r) * 0.25)       # 核心
            px = [int(bg[i] * (1 - a) + gold[i] * a) for i in range(3)]
            row += px
        rows.append(bytes(row))
    return (b'\x89PNG\r\n\x1a\n'
            + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(b''.join(rows), 6))
            + chunk(b'IEND', b''))

os.makedirs('icons', exist_ok=True)
for s in (192, 512):
    with open(f'icons/icon-{s}.png', 'wb') as f:
        f.write(make_png(s))
    print('ok', s)

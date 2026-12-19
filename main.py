import math, os, struct, zlib

W = H = 800
px = bytearray(W * H * 3)

def setp(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            setp(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                setp(x, y, c)

def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)

def ring(cx, cy, r, w, c, a0=-70, a1=70):
    for y in range(cy - r - w, cy + r + w + 1):
        for x in range(cx - r - w, cx + r + w + 1):
            d = math.hypot(x - cx, y - cy)
            a = math.degrees(math.atan2(y - cy, x - cx))
            if abs(d - r) <= w and a0 <= a <= a1:
                setp(x, y, c)

def line(x0, y0, x1, y1, w, c):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        x = round(x0 + (x1 - x0) * i / n)
        y = round(y0 + (y1 - y0) * i / n)
        circle(x, y, w, c)

def tri(a, b, d, c):
    minx = min(a[0], b[0], d[0]); maxx = max(a[0], b[0], d[0])
    miny = min(a[1], b[1], d[1]); maxy = max(a[1], b[1], d[1])
    den = (b[1] - d[1]) * (a[0] - d[0]) + (d[0] - b[0]) * (a[1] - d[1])
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            u = ((b[1] - d[1]) * (x - d[0]) + (d[0] - b[0]) * (y - d[1])) / den
            v = ((d[1] - a[1]) * (x - d[0]) + (a[0] - d[0]) * (y - d[1])) / den
            if u >= 0 and v >= 0 and u + v <= 1:
                setp(x, y, c)

# room
rect(0, 0, W, H, (255, 238, 205))
rect(0, 560, W, H, (214, 164, 116))
ellipse(430, 660, 330, 90, (116, 170, 196))
ellipse(430, 650, 290, 72, (142, 196, 218))
# window moon
rect(600, 70, 740, 230, (70, 92, 140))
circle(690, 120, 34, (255, 232, 150))
circle(672, 112, 30, (70, 92, 140))
# alarm clock, leaning and ringing
circle(205, 300, 128, (216, 48, 49))
circle(205, 300, 104, (255, 250, 235))
ellipse(112, 190, 58, 34, (216, 48, 49))
ellipse(302, 188, 58, 34, (216, 48, 49))
line(150, 415, 112, 478, 10, (90, 90, 90))
line(262, 415, 302, 478, 10, (90, 90, 90))
for ang in range(0, 360, 30):
    x = 205 + int(86 * math.cos(math.radians(ang)))
    y = 300 + int(86 * math.sin(math.radians(ang)))
    circle(x, y, 7, (60, 60, 60))
line(205, 300, 205, 232, 7, (40, 40, 40))
line(205, 300, 258, 330, 7, (40, 40, 40))
circle(205, 300, 12, (216, 48, 49))
# clock face: furious eyes and open mouth
line(150, 278, 182, 292, 6, (40, 40, 40))
line(260, 278, 228, 292, 6, (40, 40, 40))
circle(168, 296, 8, (40, 40, 40))
circle(242, 296, 8, (40, 40, 40))
ellipse(205, 352, 24, 30, (120, 30, 40))
# sound arcs bouncing off cat
for r in (150, 190, 230):
    ring(205, 300, r, 7, (240, 140, 40), -45, 45)
# sleepy orange cat on cushion
ellipse(560, 610, 190, 62, (150, 110, 190))
ellipse(560, 600, 168, 50, (176, 140, 214))
ellipse(565, 540, 150, 82, (245, 150, 55))
circle(445, 485, 78, (245, 150, 55))
tri((392, 438), (410, 378), (452, 430), (245, 150, 55))
tri((470, 428), (512, 378), (522, 442), (245, 150, 55))
tri((404, 430), (414, 398), (440, 428), (255, 190, 170))
tri((486, 426), (508, 400), (512, 436), (255, 190, 170))
ellipse(445, 522, 42, 28, (255, 214, 170))
ring(415, 482, 20, 5, (90, 50, 30), 15, 165)
ring(478, 482, 20, 5, (90, 50, 30), 15, 165)
tri((437, 508), (454, 508), (445, 520), (220, 90, 110))
line(390, 515, 330, 505, 3, (120, 90, 70))
line(392, 532, 332, 540, 3, (120, 90, 70))
line(500, 515, 560, 505, 3, (120, 90, 70))
# stripes and tail
for x in (540, 590, 640):
    line(x, 478, x - 18, 545, 9, (205, 105, 35))
ring(690, 560, 72, 16, (245, 150, 55), -80, 95)
line(690, 488, 720, 530, 10, (205, 105, 35))
# paws over ears
ellipse(382, 470, 34, 22, (255, 190, 110))
ellipse(512, 468, 34, 22, (255, 190, 110))

def chunk(kind, data):
    return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff)

def main():
    os.makedirs('/output', exist_ok=True)
    raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
    png += chunk(b'IDAT', zlib.compress(raw, 9))
    png += chunk(b'IEND', b'')
    with open('/output/entry.png', 'wb') as f:
        f.write(png)

if __name__ == '__main__':
    main()

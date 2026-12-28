"""Render the gray n favicon at all required sizes using the standard library."""

from pathlib import Path
import math
import struct
import zlib

OUTPUT = Path(__file__).resolve().parents[1] / "static"
BACKGROUND = (73, 79, 92)
FOREGROUND = (238, 238, 238)


def cubic(start, first, second, end):
    points = []
    for step in range(1, 33):
        t = step / 32
        u = 1 - t
        points.append(tuple(u**3 * start[i] + 3 * u*u*t * first[i]
                            + 3 * u*t*t * second[i] + t**3 * end[i]
                            for i in range(2)))
    return points


def glyph_outline():
    points = [(76, 182), (76, 76), (96, 76), (96, 90)]
    points += cubic(points[-1], (105, 78), (117, 72), (132, 72))
    points += cubic(points[-1], (160, 72), (176, 90), (176, 121))
    points += [(176, 182), (154, 182), (154, 124)]
    points += cubic(points[-1], (154, 103), (144, 92), (128, 92))
    points += cubic(points[-1], (108, 92), (97, 107), (97, 126))
    return points + [(97, 182)]


def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def render(size, square=False):
    samples = 4
    width = size * samples
    polygon = glyph_outline()
    edges = list(zip(polygon, polygon[1:] + polygon[:1]))
    rows = []
    for y in range(size):
        strips = []
        for sy in range(samples):
            py = (y * samples + sy + 0.5) * 256 / width
            row = bytearray(width)
            if square:
                inset = 0
            else:
                dy = max(52 - py, py - 204, 0)
                inset = 52 - math.sqrt(max(0, 52**2 - dy**2))
            left = max(0, math.ceil(inset * width / 256 - 0.5))
            right = min(width, math.ceil((256 - inset) * width / 256 - 0.5))
            row[left:right] = bytes([1]) * (right - left)
            crossings = []
            for (x1, y1), (x2, y2) in edges:
                if min(y1, y2) <= py < max(y1, y2):
                    crossings.append(x1 + (py - y1) * (x2 - x1) / (y2 - y1))
            crossings.sort()
            for a, b in zip(crossings[::2], crossings[1::2]):
                start = math.ceil(a * width / 256 - 0.5)
                end = math.ceil(b * width / 256 - 0.5)
                row[start:end] = bytes([2]) * (end - start)
            strips.append(row)
        pixels = bytearray([0])
        for x in range(size):
            counts = [strip.count(1, x * samples, (x + 1) * samples) for strip in strips]
            background = sum(counts)
            foreground = sum(strip.count(2, x * samples, (x + 1) * samples) for strip in strips)
            covered = background + foreground
            color = [round((bg * background + fg * foreground) / covered) if covered else 0
                     for bg, fg in zip(BACKGROUND, FOREGROUND)]
            pixels.extend((*color, round(255 * covered / samples**2)))
        rows.append(pixels)
    header = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 9)) + chunk(b"IEND", b""))


def main():
    icons = {}
    for size, name in [(16, "favicon-16x16.png"), (32, "favicon-32x32.png"),
                       (180, "apple-touch-icon.png"), (192, "icon-192.png"),
                       (512, "icon-512.png")]:
        icons[size] = render(size, square=size == 180)
        (OUTPUT / name).write_bytes(icons[size])
    sizes = (16, 32)
    offset = 6 + 16 * len(sizes)
    entries = []
    for size in sizes:
        entries.append(struct.pack("<BBBBHHII", size, size, 0, 0, 1, 32, len(icons[size]), offset))
        offset += len(icons[size])
    (OUTPUT / "favicon.ico").write_bytes(struct.pack("<HHH", 0, 1, len(sizes))
                                         + b"".join(entries) + b"".join(icons[s] for s in sizes))


if __name__ == "__main__":
    main()

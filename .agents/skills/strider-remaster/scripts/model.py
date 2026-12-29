"""Hard surface modelling in S3O bind coordinates. One draw hierarchy, no extra textures."""

from s3 import read
from pathlib import Path
import numpy as np
import struct
import math

# Local atlas bounds on a 320-square reference grid. Material channels
# travel together: diffuse/team paint, reflectivity, glow, and existing normals.
# Base, shadow, team marking, edge, louvre, optic, outer panel, secondary metal.
MATERIALS = {
    "noruas": [
        (231, 21, 239, 29),
        (113, 32, 118, 38),
        (91, 31, 99, 39),
        (241, 21, 249, 29),
        (61, 2, 79, 18),
        (22, 317, 27, 318),
        (1, 1, 19, 19),
        (81, 2, 99, 15),
    ],
    "catapult": [
        (112, 166, 134, 194),
        (88, 151, 97, 167),
        (138, 230, 163, 240),
        (251, 9, 260, 79),
        (71, 6, 85, 34),
        (72, 67, 84, 77),
        (31, 112, 55, 158),
        (111, 251, 171, 261),
    ],
    "Bantha": [
        (49, 231, 80, 286),
        (226, 141, 250, 150),
        (106, 279, 118, 292),
        (242, 47, 258, 56),
        (219, 10, 236, 28),
        (117, 89, 124, 97),
        (189, 252, 232, 290),
        (148, 180, 176, 192),
    ],
    "dante": [
        (203, 24, 232, 58),
        (116, 68, 151, 89),
        (83, 134, 119, 173),
        (141, 41, 153, 52),
        (160, 67, 182, 109),
        (15, 143, 20, 150),
        (9, 65, 71, 96),
        (198, 132, 260, 202),
    ],
    "Detriment": [
        (113, 90, 145, 116),
        (121, 175, 174, 186),
        (184, 23, 187, 63),
        (172, 89, 178, 101),
        (105, 216, 150, 231),
        (301, 156, 306, 166),
        (104, 44, 142, 74),
        (246, 250, 254, 275),
    ],
    "funnelweb": [
        (93, 274, 107, 284),
        (169, 101, 182, 110),
        (257, 187, 265, 190),
        (230, 212, 247, 216),
        (119, 216, 159, 252),
        (140, 108, 144, 113),
        (15, 247, 78, 280),
        (84, 134, 110, 147),
    ],
    "scorpion": [
        (70, 207, 91, 275),
        (106, 84, 123, 116),
        (97, 240, 104, 277),
        (90, 211, 93, 274),
        (96, 211, 106, 235),
        (190, 159, 195, 163),
        (74, 206, 117, 277),
        (23, 213, 45, 231),
    ],
}
STEEL, BLACK, TEAM, RIM, VENT, LENS, PANEL, TRIM = range(8)


def unit(v):
    return v / np.linalg.norm(v)


def size(p):
    return (
        sum(len(v) for _, _, v, f, a in p.values()),
        sum(len(f) // (2 if a == 2 else 3) for _, _, v, f, a in p.values()),
    )


class Model:
    def __init__(self, path):
        self.source = Path(path)
        self.b, self.textures, self.p = read(path)
        self.extra = {}

    def at(self, name, sign=1):
        self.name = name
        _, self.offset, v, f, self.mode = self.p[name]
        assert len(v) and self.mode in (0, 2)
        self.sign = sign
        self.v, self.f = self.extra.setdefault(name, ([], []))
        self.skip = len(v)

    def polygon(self, pts, mat, cap=False):
        points = np.array(pts, dtype=float)
        n = unit(np.cross(points[1] - points[0], points[2] - points[0]))
        if cap:
            uv = np.array(cap)
        else:
            uv = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
        if isinstance(mat, tuple):
            mat, rot = mat
            uv = uv[:, ::-1] if rot else uv
        x, y, r, b = MATERIALS[self.source.stem][mat]
        # Limit stretching while staying within each hand-selected UV island.
        dimensions = np.array([r - x, b - y], float)
        size3d = np.linalg.norm(
            np.linalg.lstsq(uv - uv.mean(0), points - points.mean(0), rcond=None)[0], axis=1
        )
        if (dimensions[0] > dimensions[1]) != (size3d[0] > size3d[1]) and mat not in (PANEL, VENT):
            uv = np.column_stack((uv[:, 1], 1 - uv[:, 0]))
            size3d = size3d[::-1]
        dimensions = np.minimum(dimensions, 2.1 * size3d * (dimensions / size3d).min())
        uv = ((uv - 0.5) * dimensions + [(r + x) * 0.5, (b + y) * 0.5]) / 320
        if self.source.stem != "noruas":
            uv[:, 1] = 1 - uv[:, 1]
        a = len(self.v) + self.skip
        flip = np.array([self.sign, 1, 1])
        for p, tex in zip(points, uv):
            self.v.append([*(p * flip - self.offset), *(n * flip), *tex])
        ids = list(range(a, a + len(points)))
        if self.sign < 0:
            ids.reverse()
        stride = 2 if self.mode == 2 else 1
        for j in range(1, len(points) - 1, stride):
            self.f.extend([ids[0], *ids[j : j + stride + 1]])

    def shell(self, center, axis, w, h, profile, face, cut=0.20, facets=0, tilt=0, roll=0, back=BLACK):
        """Extrude along a unit-local axis. Each row has depth, width scale, height scale, material and optional lateral shift."""
        normal = unit(np.asarray(axis, float))
        right = unit(np.cross([0, 1, 0], normal)) if abs(normal[1]) < 0.99 else np.array([1.0, 0, 0])
        up = np.cross(normal, right)
        ang = math.radians(roll)
        right, up = right * math.cos(ang) + up * math.sin(ang), up * math.cos(ang) - right * math.sin(
            ang
        )
        if facets:
            shape = [
                (
                    0.5 * math.cos((k + 0.5) * 2 * math.pi / facets),
                    0.5 * math.sin((k + 0.5) * 2 * math.pi / facets),
                )
                for k in range(facets)
            ]
        else:
            a = 0.5 - cut
            shape = (
                [(-a, -0.5), (a, -0.5), (0.5, -a), (0.5, a), (a, 0.5), (-a, 0.5), (-0.5, a), (-0.5, -a)]
                if cut
                else [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)]
            )
        coords = [(u + 0.5, 0.5 - v) for u, v in shape]
        last = None
        for z, sx, sy, m, *shift in profile:
            dx, dy = shift or (0, 0)
            row = [
                np.array(center)
                + right * (w * sx * u + dx)
                + up * (h * sy * v + dy)
                + normal * (z + tilt * (h * sy * v + dy))
                for u, v in shape
            ]
            if last is None:
                if back is not None:
                    self.polygon(row[::-1], back, coords[::-1])
            else:
                if facets and not isinstance(m, list):
                    # Across a turned surface, share adjacent vertices while preserving
                    # a hard crease between profile spans and a UV seam at the ring boundary.
                    x, y, r, b = MATERIALS[self.source.stem][m]
                    flip = np.array([self.sign, 1, 1])
                    offset = self.skip + len(self.v)
                    circumference = facets * np.linalg.norm(last[1] - last[0])
                    span = np.linalg.norm(row[0] - last[0])
                    height = min(b - y, 2.1 * (r - x) * span / circumference)
                    for k in range(facets + 1):
                        j = k % facets
                        tangent = last[(j + 1) % facets] - last[j - 1]
                        nn = unit(np.cross(tangent, row[j] - last[j]))
                        for ii, pt in enumerate((last[j], row[j])):
                            u = (x + (r - x) * k / facets) / 320
                            v = ((b + y) * 0.5 + height * (ii - 0.5)) / 320
                            self.v.append(
                                [
                                    *(flip * pt - self.offset),
                                    *(flip * nn),
                                    u,
                                    v if self.source.stem == "noruas" else 1 - v,
                                ]
                            )
                        if k:
                            i = offset + 2 * k
                            ids = [i - 2, i, i + 1, i - 1]
                            if self.sign < 0:
                                ids.reverse()
                            self.f.extend(
                                ids if self.mode == 2 else [ids[i] for i in [0, 1, 2, 0, 2, 3]]
                            )
                else:
                    for j in range(len(row)):
                        mat = m[j] if isinstance(m, list) else m
                        pts = [last[j - 1], last[j], row[j], row[j - 1]]
                        self.polygon(pts, mat)
            last = row
        if face is not None:
            self.polygon(row, face, coords)

    def plate(self, c, n, w, h, d, face=STEEL, edge=TRIM, wall=BLACK, cut=0.19, **kw):
        self.shell(
            c,
            n,
            w,
            h,
            [(-d * 0.34, 0.87, 0.87, None), (d * 0.54, 1, 1, wall), (d, 0.79, 0.79, edge)],
            face,
            cut,
            **kw,
        )

    def hub(self, c, n, w, d, face=TRIM, trim=RIM, facets=10):
        self.shell(
            c,
            n,
            w,
            w,
            [
                (-d * 0.42, 0.84, 0.84, None),
                (0.28 * d, 1, 1, BLACK),
                (0.62 * d, 0.88, 0.88, STEEL),
                (0.62 * d, 0.67, 0.67, trim),
                (0.44 * d, 0.6, 0.6, BLACK),
                (0.44 * d, 0.45, 0.45, TRIM),
                (d, 0.38, 0.38, STEEL),
            ],
            face,
            facets=facets,
        )

    def strip(self, c, n, w, h, d, m, **kw):
        self.shell(c, n, w, h, [(-d * 0.4, 1, 1, None), (d, 0.89, 0.80, BLACK)], m, cut=0, **kw)

    def save(self, out):
        # Preserve raw offsets and piece metadata. Update the data pointers only.
        b = self.b
        buf = bytearray(b[:52])

        def put(x):
            i = len(buf)
            buf.extend(x)
            return i

        def emit(i):
            name, count, child, _, _, _, _, _, _, _ = struct.unpack_from("<10i", b, i)
            n = b[name : b.index(0, name)].decode("latin1")
            _, _, v, f, _ = self.p[n]
            if n in self.extra:
                vv, ff = self.extra[n]
                v = np.vstack([v, vv])
                f = np.r_[f, ff]
            ni = put(b[i : i + 52])
            no = put(n.encode("latin1") + b"\0")
            vo = put(v.astype("<f4").tobytes())
            io = put(f.astype("<i4").tobytes())
            children = [emit(k) for k in struct.unpack_from(f"<{count}i", b, child)]
            co = put(struct.pack(f"<{count}i", *children))
            struct.pack_into("<5i", buf, ni, no, count, co, len(v), vo)
            struct.pack_into("<2i", buf, ni + 28, len(f), io)
            return ni

        emit(52)
        struct.pack_into("<ii", buf, 44, *[put(x.encode("latin1") + b"\0") for x in self.textures])
        Path(out).write_bytes(buf)


def visible(file, name, vertices):
    """Conservative comparison omitting hidden and effect-only parts from both variants."""
    if file == "dante" and vertices == 3:
        return False
    if file == "funnelweb" and name in ("gunl", "gunr"):
        return False
    if file == "Bantha" and name in ("lmissiles", "rmissiles"):
        return False
    if file == "noruas" and name in ("laserblade", "nanospray"):
        return False
    if file == "Detriment" and name.startswith("can") and ("merged" in name or "full" in name):
        return False
    return True

import numpy as np, struct, sys
from pathlib import Path


def read(file):
    b = Path(file).read_bytes()

    def s(i):
        return b[i : b.index(b"\0", i)].decode("latin1") if i else ""

    def u(fmt, i):
        return struct.unpack_from("<" + fmt, b, i)

    pieces = {}

    def rec(i, pos):
        n, c, co, v, vo, vt, pt, k, ko, ct, *xyz = u("10i3f", i)
        pos = pos + xyz
        verts = np.frombuffer(b, "<f4", v * 8, vo).reshape(-1, 8)
        idx = np.frombuffer(b, "<i4", k, ko)
        pieces[s(n)] = (i, pos, verts, idx, pt)
        for child in u(str(c) + "i", co):
            rec(child, pos)

    rec(u("i", 36)[0], np.zeros(3))
    return b, [s(x) for x in u("ii", 44)], pieces


if __name__ == "__main__":
    for f in sys.argv[1:]:
        b, t, p = read(f)
        print(
            f,
            t,
            sum(len(x[2]) for x in p.values()),
            sum(len(x[3]) // (2 if x[4] == 2 else 3) for x in p.values()),
        )
        for n, (i, pos, v, idx, pt) in p.items():
            print(
                n,
                len(v),
                pt,
                pos.round(2),
                *((pos + v[:, :3]).min(0).round(2), (pos + v[:, :3]).max(0).round(2)) if len(v) else ()
            )

import argparse, hashlib
from pathlib import Path
import numpy as np
import struct
from s3 import read
from model import Model, size, visible
import roster

FILES = {
    "Ultimatum": "noruas",
    "Merlin": "catapult",
    "Paladin": "Bantha",
    "Dante": "dante",
    "Detriment": "Detriment",
    "Funnelweb": "funnelweb",
    "Scorpion": "scorpion",
}

# Reject already-detailed or changed source assets before applying bind-space profiles.
BASE_HASHES = {
    "Bantha": "7d93e39fcea5d9b5e888215e126833a531a2dd1afe905938a5fa5a4a19cf55e2",
    "Detriment": "d9afa92f5e8563568936f2ee69f70e816350145bcc7fb1ad32af4e2f6aef7533",
    "catapult": "0893d14ba455ea01bb4e5433a17aa6ef020000c346d06ac12f2b512260198826",
    "dante": "ae31b4feb4291a01ede8bc747c820a74f067d3e6579f3f0862961e3c946a586f",
    "funnelweb": "6921e4e73c3d065e97d6e8af74ef6dcaad16f2729ee4fe8e95a07ed9242f8ec2",
    "noruas": "540d7597afed76b8c09d90ba962728f0c22814d2e7f7333b0e667dbf50b8b182",
    "scorpion": "725b0aab6ab55e2b2a54cb24401d6a0c3db2ece37ac7e35a3cfe0e8ec2775d13",
}


def validate(source, target):
    stem = Path(source).stem

    def lit_count(p):
        return np.array(size({n: d for n, d in p.items() if visible(stem, n, len(d[2]))}))

    peak = 0
    b, t, p = read(source)
    data, tex, q = read(target)
    assert b[:44] == data[:44] and t == tex and list(p) == list(q)

    def tree(buf, i):
        count, offset = struct.unpack_from("<ii", buf, i + 4)
        return [
            buf[j : buf.index(0, j)]
            for j in [
                struct.unpack_from("<i", buf, k)[0]
                for k in struct.unpack_from(f"<{count}i", buf, offset)
            ]
        ]

    for n, (i, pos, v, idx, mode) in p.items():
        j, newpos, w, g, newmode = q[n]
        assert mode == newmode and tree(b, i) == tree(data, j) and np.array_equal(pos, newpos)
        assert b[i + 40 : i + 52] == data[j + 40 : j + 52] and np.array_equal(w[: len(v)], v)
        assert np.array_equal(g[: len(idx)], idx)
        if len(w) == len(v):
            assert len(g) == len(idx)
            continue
        extra = w[len(v) :]
        assert np.isfinite(extra).all() and np.allclose(np.linalg.norm(extra[:, 3:6], axis=1), 1)
        assert extra[:, 6:].min() >= 0 and extra[:, 6:].max() <= 1
        added = g[len(idx) :]
        assert set(added) == set(range(len(v), len(w)))
        if mode == 2:
            added = added.reshape(-1, 4)[:, [0, 1, 2, 0, 2, 3]]
        a, b1, c = w[added.reshape(-1, 3)].transpose(1, 0, 2)
        u, vv = (b1 - a), (c - a)
        cross = np.cross(u[:, :3], vv[:, :3])
        area = np.linalg.norm(cross, axis=1)
        cos = (cross * a[:, 3:6]).sum(1) / area
        det = np.abs(np.linalg.det(np.stack([u[:, 6:], vv[:, 6:]], axis=1)))
        # Compare the long and short axes of the texture mapping on each added face.
        assert det.min() > 1e-10
        edges = np.stack([u, vv], axis=1).astype(float)
        sv = np.linalg.svd(np.linalg.solve(edges[:, :, 6:], edges[:, :, :3]), compute_uv=False)
        peak = max(peak, float((sv[:, 0] / sv[:, 1]).max()))
        assert area.min() > 1e-6 and cos.min() > 0.85 and det.min() > 1e-10, (
            n,
            area.min(),
            cos.min(),
            det.min(),
        )
    before, after = np.array(size(p)), np.array(size(q))
    print(f"{Path(source).stem:12} {len(p):2} pieces   {before} -> {after}   {(after/before).round(3)}")
    assert (after <= 2 * before).all()
    assert (lit_count(q) <= 2 * lit_count(p)).all()
    assert peak < 6, (stem, peak)
    print(
        f"  Without effects and optional pieces {lit_count(p)} -> {lit_count(q)}, max new UV stretch {peak:.2f}"
    )
    return before, after


def run():
    if not __debug__:
        raise RuntimeError("Run without -O to enable validation")
    parser = argparse.ArgumentParser()
    parser.add_argument("base", type=Path, help="Original Objects3d directory")
    parser.add_argument("output", type=Path, help="Separate directory for generated S3Os")
    parser.add_argument("units", nargs="*")
    args = parser.parse_args()
    if args.output.resolve() == args.base.resolve():
        parser.error("Use different input and output directories")
    args.output.mkdir(parents=True, exist_ok=True)
    for name in args.units or FILES:
        src = args.base / (FILES[name] + ".s3o")
        dest = args.output / src.name
        if hashlib.sha256(src.read_bytes()).hexdigest() != BASE_HASHES[src.stem]:
            parser.error(f"Base mesh differs from the reference for {name}. Check the source revision.")
        model = Model(src)
        getattr(roster, name.lower())(model)
        tmp = dest.with_suffix(".part")
        model.save(tmp)
        validate(src, tmp)
        tmp.replace(dest)


if __name__ == "__main__":
    run()

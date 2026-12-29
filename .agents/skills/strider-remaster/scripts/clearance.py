"""Forward ray and gun sweep regression checks in the model's firing reference pose."""

from pathlib import Path
import sys
import numpy as np
import fcl
from contacts import collision
from s3 import read


def clear_rays(stock, model, markers):
    # Test the newly added faces against a +Z ray from each stock marker.
    for n, (_, pos, v, idx, mode) in model.items():
        extra = idx[len(stock[n][3]) :]
        if not len(extra):
            continue
        if mode == 2:
            extra = extra.reshape(-1, 4)[:, [0, 1, 2, 0, 2, 3]]
        a, b, c = (v[extra.reshape(-1, 3), :3] + pos).transpose(1, 0, 2)
        edges = np.stack([(b - a)[:, :2], (c - a)[:, :2]], axis=2)
        ok = abs(np.linalg.det(edges)) > 1e-7
        for marker in markers:
            p = model[marker][1]
            uv = np.linalg.solve(edges[ok], (p[:2] - a[ok, :2])[:, :, None])[:, :, 0]
            mask = (uv.min(axis=1) >= -1e-5) & (uv.sum(1) <= 1 + 1e-5)
            hits = (a[ok, 2] + uv[:, 0] * (b - a)[ok, 2] + uv[:, 1] * (c - a)[ok, 2])[mask]
            if np.any(hits > p[2] + 1e-4):
                raise ValueError(f"{n} obstructs {marker} at Z={hits.max():.3f}")


def sweep(stock, model):
    # The AA turret yaws with both guns. Only the new roof vs. barrel pitch matters here.
    _, o, v, f, a = model["AAturret"]
    _, pivot, w, g, b = model["AAguns"]
    roof = collision(v[:, :3] + (o - pivot), f[len(stock["AAturret"][3]) :], a)
    for degrees in range(91):
        t = np.deg2rad(degrees)
        co, si = np.cos(t), np.sin(t)
        rotation = np.array([[1, 0, 0], [0, co, si], [0, -si, co]])
        guns = collision(w[:, :3] @ rotation.T, g, b)
        if fcl.collide(roof, guns, fcl.CollisionRequest(), fcl.CollisionResult()):
            raise ValueError(f"AA roof interferes at {degrees} degrees")


def run(base, output):
    tests = {
        "catapult": [f"{s}fire{i}" for s in "lr" for i in range(1, 21)],
        "scorpion": ["flare1"] + [f"flare{i}{s}" for s in "lr" for i in range(1, 4)],
        "dante": ["flame1", "flame2"] + [f"{s}f{i}" for s in "lr" for i in range(1, 4)],
        "Detriment": ["AAflare1", "AAflare2"]
        + [f"headlaser{i}" for i in range(1, 4)]
        + [f"{s}armflare{i}" for s in "lr" for i in range(1, 4)],
    }
    for file, markers in tests.items():
        stock = read(Path(base) / (file + ".s3o"))[2]
        model = read(Path(output) / (file + ".s3o"))[2]
        clear_rays(stock, model, markers)
        print(file, len(markers), "forward rays clear")
        if file == "Detriment":
            sweep(stock, model)
            print("AA roof clear at all 91 sampled elevations")


if __name__ == "__main__":
    run(*sys.argv[1:])

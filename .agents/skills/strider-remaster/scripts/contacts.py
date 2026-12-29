"""Check that each new solid reaches its animated parent mesh, directly or via other solids."""

from pathlib import Path
from model import Model
from build import FILES
import numpy as np
import fcl, roster, sys


def collision(v, f, mode):
    idx = np.array(f, dtype=np.int32)
    if mode == 2:
        idx = idx.reshape(-1, 4)[:, [0, 1, 2, 0, 2, 3]]
    tri = idx.reshape(-1, 3)
    obj = fcl.BVHModel()
    obj.beginModel(len(tri), len(v))
    obj.addSubModel(np.ascontiguousarray(np.array(v)[:, :3], dtype=np.float64), tri)
    obj.endModel()
    return fcl.CollisionObject(obj)


class Audit(Model):
    def __init__(self, path):
        super().__init__(path)
        self.shapes = {}

    def shell(self, center, *args, **kwargs):
        a, b = len(self.v), len(self.f)
        super().shell(center, *args, **kwargs)
        obj = collision(self.v[a:], np.array(self.f[b:]) - self.skip - a, self.mode)
        self.shapes.setdefault(self.name, []).append((obj, np.array(center).round(2)))

    def check(self):
        failures = 0
        for name, parts in self.shapes.items():
            i, o, v, f, a = self.p[name]
            attached = [collision(v, f, a)]
            left = parts.copy()
            while left:
                rest = []
                for piece, c in left:
                    if any(
                        fcl.collide(piece, other, fcl.CollisionRequest(), fcl.CollisionResult())
                        for other in attached
                    ):
                        attached.append(piece)
                    else:
                        rest.append((piece, c))
                if len(rest) == len(left):
                    break
                left = rest
            for piece, c in left:
                dist = min(
                    fcl.distance(piece, other, fcl.DistanceRequest(), fcl.DistanceResult())
                    for other in attached
                )
                print(self.source.stem, name, c, round(dist, 3))
                failures += 1
        print(self.source.stem, sum(map(len, self.shapes.values())), "solids,", failures, "detached")
        return failures


if __name__ == "__main__":
    count = 0
    for name in sys.argv[2:] or FILES:
        m = Audit(Path(sys.argv[1]) / (FILES[name] + ".s3o"))
        getattr(roster, name.lower())(m)
        count += m.check()
    sys.exit(int(bool(count)))

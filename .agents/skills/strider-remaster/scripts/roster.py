"""Hand-fitted armor profiles in the stock models' bind poses, in elmos."""

from model import Model, STEEL, BLACK, TEAM, RIM, VENT, LENS, PANEL, TRIM
import numpy as np

F = (0, 0, 1)
R = (0, 0, -1)
T = (0, 1, 0)
X = (1, 0, 0)
LR = ((1, "l"), (-1, "r"))


def ultimatum(m):
    # Split cowl, a slit sight and a V-shaped heavy breastplate.
    m.at("head")
    m.shell(
        (0, 38.55, 0.55),
        T,
        8.45,
        8.1,
        [
            (-2.15, 0.8, 0.89, None),
            (0.56, 1, 1, BLACK),
            (2.1, 0.71, 0.67, STEEL),
            (2.41, 0.61, 0.6, RIM),
        ],
        PANEL,
        cut=0.29,
    )
    m.plate((0, 38.43, 3.23), F, 6.52, 2.44, 1.91, BLACK, TRIM)
    m.strip((0, 38.65, 5.10), F, 4.77, 0.95, 0.32, LENS)
    m.at("torso")
    m.shell(
        (0, 32.5, 3),
        F,
        17.7,
        9.85,
        [
            (-3.1, 0.87, 0.88, None),
            (1.05, 1, 1, BLACK),
            (3.55, 0.69, 0.7, STEEL),
            (3.95, 0.6, 0.61, TRIM),
        ],
        PANEL,
        cut=0.26,
        tilt=0.15,
    )
    m.plate((0, 32.5, 6.59), F, 4.2, 6.05, 1.1, TEAM, RIM, cut=0.34, tilt=0.15)
    m.plate((0, 26.1, 2.1), F, 7.2, 4.2, 2.78, VENT, STEEL)
    for s, k in LR:
        m.at("torso", s)
        m.strip((4.59, 33.1, 6.67), F, 4.72, 1.15, 0.58, TEAM, roll=24, tilt=0.15)
        m.plate((3.27, 32, -8.7), R, 5.5, 11.6, 2.6, VENT, STEEL)
        m.plate((3.29, 37.2, -6.45), T, 4.88, 4.88, 1.96, VENT, RIM, cut=0)
        m.at("pelvis", s)
        m.plate((2.81, 24.43, 1.44), X, 7.72, 7.13, 2.75, VENT, TRIM, cut=0.22)
        m.at(k + "legtwister", s)
        m.plate((3.66, 20.8, 2.33), F, 5.01, 5.22, 2.2, STEEL, RIM, cut=0)
        m.at(k + "uparm", s)
        # The shoulder sockets are asymmetric on this unit.
        x = 11.25 if s == 1 else 12.24
        m.shell(
            (x, 34, 0),
            T,
            11.87,
            13.2,
            [
                (-4.3, 0.88, 0.8, None),
                (1.7, 1, 1, STEEL),
                (4.6, 0.79, 0.81, TRIM, -0.56, 0),
                (5.38, 0.57, 0.61, RIM, -1.06, 0),
            ],
            TEAM,
            cut=0.25,
        )
        m.plate((x, 33.84, 5.21), F, 8.1, 5.85, 2.21, TEAM, STEEL)
        m.hub((x + 4.35, 33.42, 0), X, 8.42, 2.28, TEAM, RIM)
        m.at(k + "loarm", s)
        x, y = (11.4, 17.1) if s == 1 else (12, 15.5)
        m.shell(
            (x, y, 0),
            F,
            8.19,
            11.25,
            [(-1, 0.83, 0.86, None), (2.22, 1, 1, TRIM), (4.12, 0.71, 0.8, STEEL)],
            PANEL,
            cut=0.22,
        )
        m.plate((x, y + 1, 3.9), F, 4.31, 5.74, 0.71, VENT, BLACK)
        m.hub((x + 2.84, 21, 0), X, 6.08, 1.88, TRIM, STEEL, 8)
        m.at(k + "leg", s)
        m.plate((3.66, 10.82, 3.42), F, 6.2, 12.2, 2.44, PANEL, STEEL)
        m.plate((3.66, 16.32, 4.56), F, 6.7, 5.94, 2.8, TEAM, RIM, cut=0.31)
        m.hub((6.13, 16.15, 1.63), X, 6.6, 2.2, TRIM, STEEL, 8)
        m.at(k + "foot", s)
        m.plate((3.68, 3.34, 4.62), T, 5.78, 7.32, 2.1, VENT, STEEL)


def merlin(m):
    m.at("torso")
    m.plate((0, 42.3, 15.2), F, 13.4, 10.5, 5.4, STEEL, TRIM, cut=0.28, tilt=-0.22)
    m.plate((0, 42.55, 20.25), F, 8.1, 5.1, 1.68, BLACK, RIM, tilt=-0.22)
    m.strip((0, 42.7, 21.87), F, 5.79, 1.92, 0.51, LENS, tilt=-0.22)
    m.plate((0, 48.31, 1.6), T, 11.8, 14.9, 4.62, PANEL, STEEL)
    for s, k in [(1, "r"), (-1, "l")]:
        m.at("launchers", s)
        # Armor saddles straddle the banks, leaving all firing cells open.
        for z in [-11.5, 9.6]:
            for normal in (T, (0, -1, 0)):
                m.shell(
                    (20.95, 40.52 + normal[1] * 8.56, z),
                    normal,
                    23.25,
                    7.9,
                    [
                        (-1.8, 0.89, 0.8, None),
                        (2.3, 1, 1, BLACK),
                        (4.65, 0.86, 0.77, STEEL),
                        (5.1, 0.79, 0.61, RIM),
                    ],
                    PANEL,
                )
                m.strip((20.95, 40.52 + normal[1] * 13.51, z), normal, 10.68, 3.24, 0.65, TEAM)
            m.plate((30.47, 40.52, z), X, 7.81, 21.37, 3.13, TRIM, STEEL)
        m.shell(
            (30.2, 40.52, -0.8),
            X,
            15.84,
            18.7,
            [(-1.3, 0.92, 0.9, None), (2.5, 1, 1, TRIM), (4.98, 0.81, 0.79, STEEL)],
            PANEL,
            cut=0.28,
        )
        m.hub((35.05, 40.52, -0.8), X, 12.42, 3.2, TEAM, RIM, 12)
        for y in [32.16, 48.88]:
            m.strip((21.36, y, 16.09), F, 15.54, 1.88, 1.46, RIM)
        for x in [11.5, 29.44]:
            m.strip((x, 40.52, 16.1), F, 1.18, 15.15, 1.42, TEAM)
        # Distinct cooling fins and warning stripes on the drum fairings.
        for z in [-11.5, 9.6]:
            m.plate((33.44, 40.52, z), X, 5.12, 12.09, 1.25, TEAM, BLACK, cut=0)
            for y in [38.21, 42.83]:
                m.strip((34.55, y, z), X, 3.76, 0.76, 0.57, STEEL)
        m.plate((21.15, 40.52, -16.17), R, 14.72, 17.51, 3.96, VENT, STEEL)
        for y in [35.9, 38.9, 41.9, 44.9]:
            m.strip((21.15, y, -19.93), R, 10.18, 1.28, 0.89, RIM)
        m.plate((21, 49.4, -1.03), T, 12.01, 12.89, 3.38, VENT, TRIM)
        for z in np.linspace(-4.71, 2.64, 5):
            m.strip((21, 52.72, z), T, 8.01, 0.77, 0.74, RIM)
        m.plate((21, 31.75, -1.03), (0, -1, 0), 13.2, 12.91, 2.31, VENT, STEEL)
        m.at(k + "upleg", s)
        m.plate((11.14, 23.45, -3.63), X, 10.27, 14.05, 3.14, PANEL, STEEL, roll=22)
        m.at(k + "leg", s)
        m.hub((13.07, 14.74, -7.03), X, 8.36, 2.53, TEAM, STEEL)
        m.plate((10.08, 9.13, 0.58), F, 9.24, 13.37, 3.27, STEEL, RIM, tilt=-0.78)
        m.strip((10.08, 9.53, 3.38), F, 5.4, 2.23, 0.49, TEAM, tilt=-0.78)
        m.at(k + "foot", s)
        m.plate((10.06, 3.02, 2.11), T, 8.94, 10.6, 2.11, PANEL, STEEL)


def dante(m):
    m.at("torso")
    # Low, blunt fireproof prow split by a hot intake.
    m.shell(
        (0, 51.78, 19.8),
        F,
        22.42,
        14.19,
        [
            (-5.63, 1, 1, None),
            (5.14, 0.94, 0.94, STEEL),
            (10.87, 0.67, 0.59, TRIM),
            (12.41, 0.59, 0.52, RIM),
        ],
        BLACK,
        cut=0.29,
        tilt=-0.46,
    )
    m.plate((0, 51.64, 31.9), F, 10.68, 5.6, 1.91, VENT, TRIM, cut=0, tilt=-0.46)
    m.strip((0, 52.39, 33.37), F, 8.48, 1.29, 0.52, LENS, tilt=-0.46)
    m.plate((0, 60.84, 5.7), T, 17.5, 17.88, 5.72, STEEL, TRIM, tilt=0.29)
    m.plate((0, 66.26, 5.49), T, 11.51, 12.53, 1.67, VENT, BLACK, cut=0, tilt=0.29)
    m.plate((0, 60.85, -12.34), T, 18.32, 13.89, 4.65, VENT, RIM)
    for s, k in LR:
        m.at("torso", s)
        m.plate((10.83, 49.16, 10.4), X, 18.1, 15.27, 4.36, TEAM, STEEL, cut=0.24)
        m.strip((14.98, 49.33, 10.32), X, 10.13, 2.4, 0.88, TRIM)
        m.shell(
            (9.67, 44.01, -24.46),
            R,
            10.53,
            10.53,
            [(-1, 1, 1, None), (2.8, 1, 1, STEEL), (2.8, 0.79, 0.79, RIM), (0.46, 0.68, 0.68, BLACK)],
            BLACK,
            facets=8,
        )
        m.at(k + "shield", s)
        m.shell(
            (25.25, 53.39, -1.15),
            T,
            18.82,
            23.96,
            [
                (-6.83, 0.81, 0.84, None),
                (3.1, 1, 1, TRIM),
                (9.32, 0.79, 0.71, STEEL, -1.84, 0),
                (11.32, 0.55, 0.52, RIM, -2.61, 0),
            ],
            VENT,
            cut=0.27,
        )
        m.plate((25.71, 54.77, 7.9), F, 14.31, 13.35, 4.19, TEAM, TRIM, tilt=-0.22)
        m.hub((32.33, 53.83, -1.37), X, 14.05, 3.33, TEAM, STEEL, 8)
        m.at(k + "arm", s)
        m.plate((25.74, 37.3, 10.85), T, 12.02, 22.16, 4.42, TEAM, STEEL, cut=0)
        m.plate((29.42, 32, 9.61), X, 22.26, 12.86, 4.19, PANEL, RIM)
        m.plate((25.66, 31.95, 21.01), F, 12.54, 15.52, 4.65, BLACK, STEEL)
        for y in [29.45, 31.96, 34.51]:
            m.shell(
                (25.16, y, 25.51),
                F,
                2.31,
                2.31,
                [
                    (-0.95, 1, 1, None),
                    (1.18, 1, 1, TRIM),
                    (1.18, 0.69, 0.69, RIM),
                    (0.52, 0.65, 0.65, BLACK),
                ],
                BLACK,
                facets=8,
            )
        m.at(k + "leg", s)
        m.plate((12.8, 15.93, -4.9), T, 11.78, 18.01, 4.57, TEAM, STEEL, tilt=0.32)
        m.hub((16.94, 18.29, -16.54), X, 10.57, 3.54, TRIM, STEEL, 8)
        m.at(k + "toef", s)
        m.plate((12.94, 5.31, 9.97), T, 9.52, 11.9, 2.91, PANEL, STEEL, cut=0, tilt=0.32)


def scorpion(m):
    m.at("body")
    # Overlapping chevrons taper back toward the tail pivot.
    for i, z in enumerate([-21.9, -8.6, 4.75, 18.1]):
        w = (24.4, 30.15, 33.85, 28.73)[i]
        m.shell(
            (0, 25.13, z),
            T,
            w,
            14.94,
            [
                (-3.83, 0.85, 0.87, None),
                (0.81, 1, 1, BLACK),
                (5.47, 0.66, 0.84, STEEL),
                (6.14, 0.57, 0.69, TRIM),
            ],
            PANEL,
            tilt=0.178,
            cut=0.27,
        )
        m.strip((0, 31.13, z), T, 5.23, 8.89, 0.82, TEAM, tilt=0.178)
    m.plate((0, 23.17, 30.94), T, 25.17, 13.97, 5.72, PANEL, STEEL, tilt=0.24)
    m.plate((0, 19.2, 34.95), F, 15.07, 7.31, 3.11, BLACK, TRIM)
    m.strip((0, 19.4, 38), F, 9.56, 1.99, 0.54, LENS)
    m.at("tailgun")
    m.shell(
        (0, 60.18, -41.95),
        T,
        15.64,
        21.27,
        [(-6.06, 0.86, 0.9, None), (0.89, 1, 1, BLACK), (6.28, 0.63, 0.64, STEEL)],
        PANEL,
        cut=0.31,
        tilt=0.1,
    )
    m.plate((0, 58.65, -26.2), F, 10.89, 9.78, 4.5, BLACK, TRIM)
    m.strip((0, 59.3, -21.78), F, 6.25, 3.64, 0.69, LENS)
    for s, k in LR:
        m.at("tailgun", s)
        m.strip((3.27, 65.91, -41.26), T, 1.89, 10.34, 1.07, TRIM, tilt=0.10)
        m.hub((6.75, 59.92, -42.36), X, 11.18, 3.96, TEAM, STEEL, 8)
        m.at("gun" + k, s)
        # Claw shells sit behind the three original, independently animated muzzles.
        m.plate((28.25, 33.12, 39.09), T, 17.59, 17.6, 4.67, PANEL, STEEL, cut=0.25)
        m.strip((28.25, 37.47, 39.09), T, 4.46, 12.57, 1.04, TEAM)
        m.shell(
            (33.9, 28.72, 40.75),
            X,
            18.0,
            11.51,
            [(-2.4, 0.8, 0.8, None), (2.38, 1, 1, BLACK), (5.31, 0.8, 0.74, STEEL)],
            PANEL,
            cut=0.32,
        )
        m.plate((28, 26, 37.17), (0, -1, 0), 13.35, 16.03, 4.71, VENT, STEEL)
        for j, (x, z) in enumerate([(29.52, -33.55), (36.55, -3.76), (36.21, 20.29)]):
            m.at("shin" + str(j + (4 if s == 1 else 1)), s)
            m.shell(
                (x, 21.3, z),
                T,
                11.46,
                10.94,
                [(-4.86, 0.72, 0.8, None), (1.18, 1, 1, TRIM), (5.69, 0.73, 0.71, STEEL, 0.81, 0)],
                PANEL,
                cut=0.24,
                tilt=0.18,
            )
            m.strip((x + 0.83, 26.81, z), T, 2.76, 6.61, 0.75, TEAM, tilt=0.18)
            m.strip((x + 4.85, 21.52, z), X, 6.56, 3.66, 1.63, VENT)


def funnelweb(m):
    # Ceramic vanes and cyan projector rings follow the original abdomen.
    m.at("gaster")
    for z, w, y in [
        (-40.5, 28, 33.52),
        (-30.17, 34, 36.08),
        (-19.06, 40.45, 40.24),
        (-7.22, 37.12, 41.69),
        (4.91, 31.33, 40.23),
    ]:
        m.shell(
            (0, y, z),
            T,
            w,
            13.68,
            [
                (-8.2, 0.9, 0.9, None),
                (-1.25, 1, 1, BLACK),
                (3.06, 0.88, 0.9, STEEL),
                (4.14, 0.73, 0.73, RIM),
            ],
            TRIM,
            cut=0.31,
            tilt=-0.16,
        )
        m.plate((0, y + 3.75, z), T, 13.94, 8.94, 2.24, VENT, STEEL, tilt=-0.16)
        m.strip((0, y + 5.81, z), T, 9.61, 1.8, 0.58, TEAM, tilt=-0.16)
    m.hub((0, 26.28, -47.13), R, 19.44, 7.33, LENS, TEAM, 12)
    m.at("shield")
    m.shell(
        (0, 20.08, 16.82),
        F,
        26.33,
        19.81,
        [
            (-5.21, 0.9, 0.78, None),
            (1.17, 1, 1, BLACK),
            (4.55, 0.88, 0.91, STEEL),
            (5.65, 0.71, 0.8, TRIM),
        ],
        BLACK,
        cut=0.31,
    )
    m.hub((0, 21, 22.06), F, 14, 4.35, LENS, TEAM, 12)
    m.shell((0, 21, 26.3), F, 6.07, 6.07, [(-1, 1, 1, None), (0.85, 0.86, 0.86, TEAM)], LENS, facets=12)
    for s, k in [(1, "r"), (-1, "l")]:
        m.at("gaster", s)
        for z, x, y in [(-32.63, 13.3, 26.66), (-13.83, 14.61, 30.85), (3.69, 10.84, 30.2)]:
            m.plate((x, y, z), X, 17.99, 17.01, 5.75, STEEL, TRIM, cut=0.29)
            m.hub((x + 5.5, y, z), X, 11.69, 3.23, TEAM, BLACK, 10)
        for z, x in [(-22.4, 10.8), (-2.83, 9.1)]:
            m.shell(
                (x, 39, z),
                T,
                12.1,
                14.32,
                [
                    (-6.93, 1, 1, None),
                    (4.03, 0.97, 0.93, STEEL),
                    (7.25, 0.84, 0.77, TRIM),
                    (7.84, 0.78, 0.7, TEAM),
                    (10.63, 0.58, 0.56, STEEL),
                ],
                PANEL,
                facets=10,
            )
        for label, foot, root, knee, end in [
            ("bac", "back", (9, 16, -6), (32.17, 30.69, -19.33), (44.82, 14.31, -25.65)),
            ("mid", "midd", (9, 16, 0), (36.28, 32.32, 0), (51.84, 14.85, 0)),
            ("fro", "fron", (7, 16, 8), (26.76, 31.32, 26.76), (35.64, 14.85, 35.1)),
        ]:
            x, y, z = knee
            m.at("thigh_" + label + k, s)
            pos = np.array(knee) * 0.63 + np.array(root) * 0.37
            angle = {"bac": -29, "mid": 0, "fro": 45}[label]
            m.plate(pos, T, 22.1, 10.7, 8.41, STEEL, TRIM, cut=0.34, roll=-angle)
            m.at("shank_" + label + k, s)
            n = tuple(np.array([x, 0, z]) / np.hypot(x, z))
            m.shell(
                knee,
                T,
                14.1,
                15.2,
                [
                    (-5.94, 0.92, 0.96, None),
                    (4.84, 1, 1, STEEL),
                    (8.9, 0.77, 0.72, TRIM),
                    (9.75, 0.54, 0.52, TEAM),
                ],
                BLACK,
                facets=10,
            )
            m.hub((x, y + 9.37, z), T, 7.4, 2.21, LENS, STEEL, 10)
            m.hub(np.array(knee) + np.array(n) * 5.51, n, 8.19, 2.66, LENS, TEAM, 10)
            shin = np.array(knee) * 0.44 + np.array(end) * 0.56
            m.shell(
                shin,
                n,
                12.66,
                20.03,
                [
                    (-5, 0.83, 0.79, None),
                    (3.29, 1, 1, TRIM),
                    (8.2, 0.79, 0.79, STEEL),
                    (9.01, 0.52, 0.62, RIM),
                ],
                VENT,
                cut=0.26,
                tilt=-0.33,
            )
            for a in [-3.11, 2.53]:
                m.strip(
                    shin + np.array(n) * (8.84 - 0.33 * a) + [0, a, 0],
                    n,
                    7.84,
                    1.11,
                    0.61,
                    TEAM,
                    tilt=-0.33,
                )
            m.at("foot_" + foot + k, s)
            m.plate((end[0], 8.65, end[2]), n, 5.21, 7.12, 4.16, TRIM, STEEL, tilt=-0.34)


def paladin(m):
    m.at("head")
    m.shell(
        (0, 82.1, -1.17),
        T,
        16.36,
        20.64,
        [
            (-5.01, 0.89, 0.93, None),
            (1.0, 1, 1, BLACK),
            (5.42, 0.79, 0.72, STEEL),
            (6.8, 0.52, 0.52, TRIM),
        ],
        PANEL,
        cut=0.32,
    )
    m.plate((0, 79.53, 7.14), F, 13.84, 7.52, 4.29, BLACK, RIM, tilt=-0.24)
    m.strip((0, 78.34, 11.55), F, 9.24, 2.01, 0.54, LENS, tilt=-0.24)
    m.at("torso")
    m.shell(
        (0, 65.6, 8.78),
        F,
        30.76,
        22.15,
        [
            (-8.25, 0.9, 0.9, None),
            (2.08, 1, 1, BLACK),
            (6.02, 0.78, 0.72, STEEL),
            (6.92, 0.68, 0.6, RIM),
        ],
        PANEL,
        cut=0.25,
        tilt=0.16,
    )
    m.hub((0, 65.75, 15.31), F, 11.88, 3.49, LENS, TRIM, 12)
    for j in [0, 1]:
        m.plate((0, 56.32 - j * 4.29, 9.32), F, 18.31 - j * 2.11, 5.51, 3.87, VENT, TRIM, tilt=0.28)
    m.at("pelvis")
    m.plate((0, 41.81, 6.01), F, 16.25, 13.21, 5.12, TRIM, STEEL, tilt=-0.19)
    for s, k in LR:
        m.at("torso", s)
        m.plate((10.46, 67.48, 12.61), F, 12.81, 15.17, 4.12, STEEL, TRIM, roll=-28, tilt=0.12)
        m.strip((10.46, 67.48, 16.34), F, 3.15, 10.98, 1.18, TEAM, roll=-28, tilt=0.12)
        m.plate((11.91, 62.15, -22.41), R, 12.46, 23.47, 5.37, VENT, STEEL)
        for y in np.linspace(56.39, 67.9, 4):
            m.strip((11.9, y, -27.47), R, 7.92, 1.64, 1.13, RIM)
        m.at(k + "arm", s)
        # Crest over the stock triangular pauldrons with a brushed metallic border.
        m.shell(
            (24.15, 76.4, 1.25),
            T,
            31.42,
            24.36,
            [
                (-9.62, 0.91, 0.81, None),
                (0.64, 1, 1, TRIM),
                (7.52, 0.64, 0.74, STEEL, -5.13, 0),
                (11.62, 0.42, 0.54, TEAM, -7.42, 0),
                (12.78, 0.32, 0.41, RIM, -8.21, 0),
            ],
            PANEL,
            cut=0.22,
        )
        m.plate((26.03, 73.25, 10.72), F, 22.72, 18.74, 5.87, STEEL, TRIM, roll=-14, tilt=-0.23)
        # Swept, overlapping plates echo the stock shoulder markings.
        for j in range(3):
            m.plate(
                (25.97 + 0.98 * (j - 1), 73.28 + 3.92 * (j - 1), 16.45 - 0.94 * (j - 1)),
                F,
                15.29 - 1.4 * j,
                4.53,
                1.56,
                TEAM,
                BLACK,
                cut=0.15,
                roll=-14,
                tilt=-0.23,
            )
        m.strip((15.93, 88.9, 1.26), T, 7.79, 3.51, 0.84, VENT)
        # Inset two long painted panels on each swept upper slope.
        for z in [-3.1, 4.93]:
            m.plate((33.11, 80.61, z), (0.538, 0.843, 0), 7.63, 13.73, 1.76, TEAM, BLACK, cut=0.11)
        m.hub((36.81, 73.92, 0.97), X, 18.47, 4.32, TRIM, BLACK, 12)
        m.plate((25.74, 73.96, -8.21), R, 17.84, 16.81, 5.68, VENT, STEEL)
        m.at(k + "armgun", s)
        m.shell(
            (20.12, 55.97, 7.82),
            T,
            17.9,
            30.52,
            [
                (-4.57, 0.9, 0.93, None),
                (1.81, 1, 1, BLACK),
                (6.23, 0.74, 0.82, STEEL),
                (6.88, 0.59, 0.68, TRIM),
            ],
            PANEL,
            cut=0.21,
        )
        m.plate((26.36, 49.37, 6.37), X, 25.84, 14.78, 5.32, TEAM, STEEL, cut=0.28)
        m.strip((31.45, 49.28, 13.42), X, 4.61, 9.41, 1.26, VENT)
        m.hub((31.35, 49.37, 3.72), X, 10.69, 2.33, TRIM, BLACK, 10)
        m.plate((20.13, 43.65, 9.51), (0, -1, 0), 14.62, 23.4, 4.11, VENT, TRIM)
        m.plate((20.17, 49.5, -8.09), R, 14.33, 13.97, 3.72, PANEL, RIM)
        m.hub((20.16, 49.62, -11.63), R, 9.43, 2.01, LENS, STEEL, 8)
        for z in [2.1, 6.41, 10.72, 15.02]:
            m.strip((20.12, 62.51, z), T, 8.33, 1.71, 1.14, RIM)
        m.at(k + "upleg", s)
        m.plate((14.71, 36.64, 0.57), X, 17.03, 20.61, 6.23, PANEL, STEEL, tilt=-0.22)
        m.hub((19.21, 39.72, 0.45), X, 11.77, 3.18, TRIM, RIM)
        m.at(k + "leg", s)
        m.shell(
            (10.93, 15.72, 5.66),
            F,
            14.37,
            21.35,
            [(-4, 0.83, 0.92, None), (2.17, 1, 1, BLACK), (5.43, 0.71, 0.84, STEEL)],
            PANEL,
            cut=0.24,
        )
        m.plate((10.91, 24.02, 7.73), F, 16.28, 12.21, 5.33, TRIM, STEEL, cut=0.29)
        m.strip((10.91, 24.02, 12.91), F, 8.39, 3.29, 0.9, TEAM)
        m.hub((16.16, 23.38, 1.14), X, 11.63, 3.21, TRIM, STEEL)
        m.plate((10.91, 15.52, -5.47), R, 11.03, 16.32, 4.18, VENT, TRIM)
        for y in [10.63, 13.41, 16.22]:
            m.strip((10.93, y, 10.89), F, 8.42, 1.31, 0.92, RIM)
        m.at(k + "foot", s)
        m.plate((10.95, 6.42, -1.02), T, 16.8, 14.04, 3.82, TRIM, STEEL)
        m.at(k + "toef", s)
        m.plate((10.92, 4.79, 10.04), T, 12.31, 11.7, 3.51, TEAM, STEEL, tilt=0.35)


def detriment(m):
    # Fortress crest, heavy breastplate and two banks of three travelling recoil sleeves.
    m.at("head")
    m.shell(
        (0, 126.29, 7.85),
        T,
        19.85,
        28.22,
        [
            (-9.42, 0.83, 0.9, None),
            (3.39, 1, 1, BLACK),
            (7.03, 0.89, 0.76, STEEL),
            (9.63, 0.61, 0.62, TRIM),
        ],
        PANEL,
        cut=0.32,
        tilt=0.11,
    )
    m.plate((0, 124.83, 17.76), F, 18.46, 9.2, 7.22, BLACK, STEEL, tilt=-0.34)
    m.strip((0, 126.04, 24.38), F, 12.45, 2.12, 0.88, LENS, tilt=-0.34)
    m.at("torso")
    m.shell(
        (0, 105.9, 12.2),
        F,
        42.45,
        27.9,
        [
            (-12.7, 0.8, 0.95, None),
            (4.55, 1, 1, BLACK),
            (10.33, 0.86, 0.77, STEEL),
            (11.74, 0.63, 0.56, TRIM),
        ],
        PANEL,
        cut=0.24,
        tilt=0.01,
    )
    m.hub((0, 105.57, 23.69), F, 16.59, 6.18, LENS, RIM, 12)
    for j in (0, 1):
        m.plate((0, 94.67 - j * 6.35, 11.7), F, 28.64 - 3 * j, 8.94, 6.65, VENT, STEEL, tilt=0.29)
    m.at("pelvis")
    m.plate((0, 79.7, 12.1), F, 21.35, 16.19, 6.72, PANEL, RIM, tilt=-0.38)
    m.at("AAturret")
    m.plate((0, 144.77, -10.76), T, 6.25, 18.24, 4.16, VENT, STEEL)
    m.at("shouldercannon")
    for y in [135.7, 151.24]:
        m.shell(
            (14.31, y, -22.22),
            T,
            13.05,
            13.06,
            [
                (-2.43, 0.88, 0.88, None),
                (-1.57, 1, 1, STEEL),
                (1.71, 1, 1, TRIM),
                (2.12, 0.88, 0.88, RIM),
            ],
            BLACK,
            facets=10,
        )
    for s, k in LR:
        m.at("torso", s)
        m.plate((14.67, 110.23, 19.87), F, 11.49, 16.28, 6.16, TRIM, STEEL, roll=-24, tilt=0.19)
        m.strip((14.57, 110.31, 25.85), F, 2.64, 9.26, 0.65, TEAM, tilt=0.19, roll=-24)
        m.plate((11.31, 113.21, -23.82), R, 13.98, 29.07, 6.29, VENT, STEEL)
        m.at(k + "arm", s)
        m.shell(
            (35.38, 119.14, -4.37),
            T,
            35.85,
            35.12,
            [
                (-11.76, 0.92, 0.84, None),
                (5.2, 1, 1, BLACK),
                (13.92, 0.88, 0.83, STEEL),
                (17.24, 0.64, 0.63, TEAM),
                (18.61, 0.49, 0.52, RIM),
            ],
            VENT,
            cut=0.25,
            tilt=0.13,
        )
        m.plate((35.68, 120.13, 9.72), F, 28.06, 26.36, 9.81, PANEL, STEEL, cut=0.25, tilt=-0.29)

        m.shell(
            (49.38, 120.36, -4.5),
            X,
            29.34,
            28.22,
            [(-5.84, 0.9, 0.87, None), (2.12, 1, 1, TRIM), (6.88, 0.87, 0.82, STEEL)],
            PANEL,
            cut=0.26,
        )
        m.strip((35.73, 116.48, 20.25), F, 12.53, 1.4, 0.87, RIM, tilt=-0.29)
        m.plate((35.84, 121.25, 18.94), F, 17.69, 6.71, 2.32, TEAM, TRIM, tilt=-0.29)
        for z in [-9.82, 1.1]:
            m.strip((55.74, 121.19, z), X, 2.81, 16.64, 1.23, TEAM)
        m.hub((56.02, 120.37, -4.43), X, 19.84, 5.62, TRIM, RIM, 12)
        m.plate((34.7, 119.9, -18.24), R, 26.57, 24.01, 7.12, VENT, STEEL)
        for y in np.linspace(113.23, 126.57, 5):
            m.strip((34.72, y, -25.08), R, 17.32, 1.27, 1.61, TRIM)
        for z in [-11.21, -7.05, -2.9, 1.25]:
            m.strip((35.31, 137.48 - 0.13 * (z + 4.37), z), T, 14.11, 1.64, 1.42, STEEL, tilt=0.13)
        m.plate((44.48, 96.4, -10.43), X, 20.67, 24.17, 6.69, TRIM, STEEL)
        m.hub((48.4, 83.59, -14.27), X, 15.34, 5.12, BLACK, RIM)
        m.at(k + "armcannon", s)
        m.shell(
            (43.54, 81.12, 6.4),
            T,
            33.68,
            52.35,
            [
                (-8.76, 0.84, 0.9, None),
                (3.24, 1, 1, TRIM),
                (9.37, 0.84, 0.82, STEEL),
                (11.15, 0.64, 0.69, RIM),
            ],
            PANEL,
            cut=0.17,
        )
        m.plate((56.93, 74.68, 3.05), X, 51.82, 25.09, 8.01, PANEL, TRIM)
        m.hub((64.65, 74.79, -7.09), X, 15.84, 3.55, TEAM, STEEL)
        m.strip((64.77, 74.87, 2.74), X, 5.18, 17.12, 1.02, TEAM)
        m.plate((64.29, 74.99, 11.21), X, 13.46, 13.8, 2.64, VENT, RIM)
        m.strip((43.55, 91.99, 19.39), T, 18.3, 4.09, 1.03, TEAM)
        for z in [-6.8, -2.41, 2.04, 6.43, 10.83, 15.21]:
            m.strip((43.57, 91.89, z), T, 17.2, 2.11, 1.64, BLACK)
        m.plate((43.53, 65.24, 4.38), (0, -1, 0), 26.72, 40.17, 6.15, VENT, STEEL)
        m.plate((43.54, 73.42, -30.05), R, 25.43, 20.42, 6.57, BLACK, STEEL)
        m.hub((43.54, 73.42, -36.39), R, 14.11, 3.29, TRIM, RIM)
        for i, (x, y) in enumerate([(50.05, 80.57), (37.05, 80.57), (43.55, 70.16)]):
            m.at(k + "armbarrel" + str(i + 1), s)
            for z, d, w in [(43.63, 9.2, 10.93), (62.01, 5.12, 10.41)]:
                # Seat both ends of each sleeve inside the barrel skin.
                m.shell(
                    (x, y, z),
                    F,
                    w,
                    w,
                    [
                        (-d * 0.54, 0.46, 0.46, None),
                        (-d * 0.43, 1, 1, STEEL),
                        (d * 0.27, 1, 1, TRIM),
                        (d * 0.42, 0.89, 0.89, RIM),
                        (d * 0.42, 0.46, 0.46, BLACK),
                        (-d * 0.54, 0.46, 0.46, BLACK),
                    ],
                    None,
                    facets=10,
                    back=None,
                )
        m.at(k + "upleg", s)
        m.plate((26.18, 68.57, 5.44), X, 27.42, 36.17, 10.61, PANEL, STEEL, tilt=-0.24)
        m.hub((34.42, 75.52, 4.76), X, 16.77, 5.99, TRIM, RIM)
        m.plate((18.42, 65.23, 14.43), F, 21.93, 29.38, 7.69, TRIM, STEEL, tilt=-0.21)
        m.at(k + "midleg", s)
        m.shell(
            (18.67, 47.43, 18.36),
            F,
            27.03,
            26.74,
            [(-10.41, 0.9, 0.8, None), (4.24, 1, 1, TRIM), (10.65, 0.77, 0.72, STEEL)],
            PANEL,
            cut=0.26,
            tilt=0.27,
        )
        m.strip((18.65, 48.48, 29.17), F, 12.81, 4.39, 1.15, TEAM, tilt=0.27)
        m.hub((26.02, 50.24, 9.49), X, 18.4, 5.4, TRIM, RIM)
        m.at(k + "leg", s)
        m.shell(
            (18.96, 29.13, 0.58),
            F,
            25.93,
            33.14,
            [(-14.49, 0.78, 0.9, None), (1.76, 1, 1, TRIM), (8.9, 0.8, 0.81, STEEL)],
            PANEL,
            cut=0.2,
            tilt=-0.45,
        )
        m.plate((29.41, 29.07, -10.31), X, 22.17, 30.48, 7.62, VENT, STEEL, roll=20)
        m.hub((31.58, 40.73, -16.41), X, 13.51, 5.26, TRIM, RIM)
        for y in [21.45, 26.63, 31.82]:
            m.strip((18.81, y, 9.2 - 0.45 * (y - 29.13)), F, 15.81, 2.42, 1.13, TRIM, tilt=-0.45)
        m.at(k + "foot", s)
        m.plate((18.66, 12.82, -2.61), T, 26.18, 24.65, 7.14, TRIM, STEEL)
        m.hub((30.06, 8.79, -2.26), X, 13.05, 4.13, TRIM, BLACK)
        m.at(k + "ftoe", s)
        m.plate((18.66, 9.02, 21.17), T, 21.49, 24.72, 6.46, PANEL, STEEL, tilt=0.26)
        for z in [16.7, 22.73, 28.25]:
            m.strip((18.66, 15.18 - 0.26 * (z - 21.17), z), T, 14.42, 2.76, 1.14, TRIM, tilt=0.26)

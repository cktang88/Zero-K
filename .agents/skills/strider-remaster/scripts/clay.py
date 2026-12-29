"""Run via Blender for texture-free bind pose comparisons."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy as B
import numpy as np
from mathutils import Vector, Matrix
from build import FILES
from s3 import read
from model import visible

args = sys.argv[sys.argv.index("--") + 1 :]
root, out = map(Path, args[:2])
out.mkdir(parents=True, exist_ok=True)
for name in args[2:] or FILES:
    B.ops.wm.read_factory_settings(use_empty=True)
    scene = B.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 9
    scene.cycles.max_bounces = 2
    scene.cycles.use_denoising = False
    scene.world = B.data.worlds.new("soft")
    scene.world.color = (0.38, 0.44, 0.52)
    scene.view_settings.view_transform = "Khronos PBR Neutral"
    mat = B.data.materials.new("Cast steel")
    mat.use_nodes = True
    bs = mat.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Metallic"].default_value = 0.24
    bs.inputs["Roughness"].default_value = 0.51
    bs.inputs["Base Color"].default_value = (0.39, 0.44, 0.47, 1)
    file = FILES[name]
    h, width, el = {
        "Ultimatum": (22, 60, 18),
        "Merlin": (30, 88, 24),
        "Paladin": (50, 133, 19),
        "Dante": (41, 116, 24),
        "Detriment": (77, 211, 21),
        "Funnelweb": (24, 135, 31),
        "Scorpion": (33, 144, 30),
    }[name]
    for n, (_, pos, v, idx, mode) in read(root / (file + ".s3o"))[2].items():
        if not len(v) or not visible(file, n, len(v)):
            continue
        mesh = B.data.meshes.new(n)
        faces = idx.reshape(-1, 4 if mode == 2 else 3)
        if file == "noruas":
            # The old double-sided mesh has coincident, opposite faces. Cycles
            # renders both sides, so keep one per location in both studio views.
            unique = {}
            for face in faces:
                key = tuple(sorted(map(tuple, v[face, :3])))
                unique.setdefault(key, face)
            faces = np.array(list(unique.values()))
        mesh.from_pydata((pos + v[:, :3]).tolist(), [], faces.tolist())
        mesh.update()
        mesh.shade_smooth()
        mesh.normals_split_custom_set_from_vertices(v[:, 3:6].tolist())
        obj = B.data.objects.new(n, mesh)
        scene.collection.objects.link(obj)
        mesh.materials.append(mat)
    B.ops.mesh.primitive_plane_add(size=2000)
    plane = B.context.object
    plane.rotation_euler = (np.pi / 2, 0, 0)
    floor = B.data.materials.new("ground")
    floor.diffuse_color = (0.054, 0.077, 0.108, 1)
    plane.data.materials.append(floor)
    B.ops.object.light_add(type="SUN")
    sun = B.context.object
    sun.data.energy = 3.2
    sun.data.angle = 0.32
    sun.data.color = (1, 0.935, 0.84)
    sun.rotation_euler = Vector((0.55, -0.93, -0.72)).to_track_quat("-Z", "Y").to_euler()
    B.ops.object.camera_add()
    scene.camera = cam = B.context.object
    angle = np.radians(37)
    z = Vector((np.sin(angle), np.tan(np.radians(el)), np.cos(angle))).normalized()
    x = Vector((0, 1, 0)).cross(z).normalized()
    cam.location = Vector((0, h, 0)) + z * 500
    cam.rotation_euler = Matrix([x, z.cross(x), z]).transposed().to_euler()
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = width
    cam.data.clip_end = 3000
    scene.render.resolution_x = 672
    scene.render.resolution_y = 576
    scene.render.filepath = str((out / (name + ".png")).resolve())
    B.ops.render.render(write_still=True)

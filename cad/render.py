"""Offscreen renders of printed parts (pyvista). usage: render.py out.png part[:color] ... [--views iso,front,end,back,top]"""
import sys, os, pyvista as pv, numpy as np
pv.OFF_SCREEN = True
STL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "stl")
args = [a for a in sys.argv[2:] if not a.startswith("--")]
views = (next((a.split("=")[1] for a in sys.argv if a.startswith("--views=")), "iso,front,end,back")).split(",")
cols = ["#3a3f47", "#e0a526", "#8a8f99", "#2f6f4f", "#b04040", "#4060b0"]
cams = {"iso": [(160, 120, 200), (0, 0, -15), (0, 1, 0)], "front": [(0, 0, 260), (0, 0, -15), (0, 1, 0)],
        "end": [(260, 10, -15), (0, 0, -15), (0, 1, 0)], "back": [(-120, 60, -260), (0, 0, -15), (0, 1, 0)],
        "top": [(0, 260, -15), (0, 0, -15), (0, 0, -1)], "under": [(80, -200, 120), (0, 0, -15), (0, 1, 0)],
        "endl": [(-260, 10, -15), (0, 0, -15), (0, 1, 0)]}
pl = pv.Plotter(off_screen=True, shape=(1, len(views)), window_size=(560 * len(views), 520), border=False)
for j, v in enumerate(views):
    pl.subplot(0, j)
    for i, a in enumerate(args):
        n, _, c = a.partition(":")
        m = pv.read(os.path.join(STL, n + ".stl")) if os.path.exists(os.path.join(STL, n + ".stl")) else pv.read(n)
        pl.add_mesh(m, color=c or cols[i % len(cols)], smooth_shading=False, specular=0.3)
    pl.camera_position = cams[v]; pl.camera.zoom(1.25 if v != "iso" else 1.15)
    pl.add_text(v, font_size=10)
pl.set_background("white")
pl.screenshot(sys.argv[1])

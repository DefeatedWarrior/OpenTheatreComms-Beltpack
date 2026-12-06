import pyvista as pv, json, os, numpy as np
pv.OFF_SCREEN = True
A = "/home/claude/work/asm"; O = "/home/claude/work/asmdoc"
EX = json.load(open(f"{A}/explode.json"))
def col(n):
    if n.startswith("tpu") or n.startswith("knob"): return "#c84b3a"
    if "numeral" in n: return "#151517"
    if n.startswith("keycap"): return "#f1ead2"
    if n in ("main_pcb", "top_pcb", "xlr_pcb", "dock_pcb", "pack_lid_pcb"): return "#2f8f5f"
    if n in ("cell",): return "#3a62b0"
    if n in ("xlr4", "standoff_H1"): return "#a7acb4"
    if n in ("front_shell", "back_shell", "top_plate"): return "#d5d8de"
    if n in ("battery_pack", "belt_plate"): return "#5b6068"
    if n.startswith("antenna"): return "#c9a227"
    return "#c2c6cc"
SKIP = {"joint_seal", "coax", "coax_b"}
def shot(fn, parts, cam, zoom=1.0, explode=0.0, size=(1500, 1000), opacity=None, offs=None):
    pl = pv.Plotter(off_screen=True, window_size=size); pl.set_background("white")
    for n in parts:
        f = f"{A}/{n}.stl"
        if not os.path.exists(f) or n in SKIP: continue
        m = pv.read(f)
        if explode: m = m.translate(np.array(EX.get(n, [0, 0, 0])) * explode, inplace=False)
        if offs and n in offs: m = m.translate(np.array(offs[n]), inplace=False)
        pl.add_mesh(m, color=col(n), smooth_shading=False, specular=0.2, opacity=(opacity or {}).get(n, 1.0))
    pl.camera_position = cam; pl.camera.zoom(zoom); pl.screenshot(f"{O}/{fn}"); pl.close()
ALL = [n[:-4] for n in os.listdir(A) if n.endswith(".stl")]
shot("exploded.png", ALL, [(330, 230, 380), (0, 10, -15), (0, 1, 0)], zoom=1.15, explode=1.0, size=(1500, 1300))
front = ["front_shell", "front_buttons", "xlr4", "xlr_pcb", "antenna", "antenna_b", "power_plunger", "dock_pcb"]
shot("front_inside.png", front, [(-40, 40, -220), (0, -5, -10), (0, 1, 0)], zoom=1.35)
shot("main_board_in.png", front + ["main_pcb", "standoff_H1", "esp32s3", "lr2021", "usb_c", "trrs", "codec", "charger"], [(-40, 40, -220), (0, -5, -10), (0, 1, 0)], zoom=1.35)
top = ["top_plate", "top_pcb", "dial_hood_left", "dial_hood_right", "hub_left", "hub_right", "knob_left", "knob_right", "enc_left", "enc_right", "oled_glass",
       "keycap_1", "keycap_2", "keycap_3", "keycap_4", "keycap_1_numeral", "keycap_2_numeral", "keycap_3_numeral", "keycap_4_numeral", "status_pipe_L", "status_pipe_R"]
shot("top_module.png", top, [(110, 150, -210), (0, 28, -16), (0, 1, 0)], zoom=1.35)
closed = ["front_shell", "back_shell", "top_plate", "tpu_top", "tpu_bottom", "knob_left", "knob_right", "keycap_1", "keycap_2", "keycap_3", "keycap_4",
          "keycap_1_numeral", "keycap_2_numeral", "keycap_3_numeral", "keycap_4_numeral", "front_buttons", "dial_hood_left", "dial_hood_right", "power_plunger", "xlr4"]
shot("closed_front.png", closed, [(160, 110, 230), (0, 0, -15), (0, 1, 0)], zoom=1.3)
back = ["front_shell", "back_shell", "top_plate", "tpu_top", "tpu_bottom", "knob_left", "knob_right", "dial_hood_left", "dial_hood_right", "battery_pack", "belt_plate", "cell", "battery_lid"]
shot("battery.png", back, [(-190, 70, -300), (0, -8, -50), (0, 1, 0)], zoom=1.05, offs={"battery_pack": [0, 0, -40], "cell": [0, 0, -62], "battery_lid": [0, 0, -84], "belt_plate": [0, -25, -112]})
print("done")

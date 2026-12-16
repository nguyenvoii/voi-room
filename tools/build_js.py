"""Rebuild the site's JS from the pristine copy with a tuned dark mode.
Dark mode = cool, low-chroma moonlight (ambient + directional) and explicit dark disc colours;
light mode is untouched (floor.setColor() restores the original behaviour)."""
import sys, json
SRC = "C:/Users/Voi/my-room-site/_resources/Wrapper.astro_astro_type_script_index_0_lang.CWKz2Y_a.orig.js"
DST = "C:/Users/Voi/my-room-site/_resources/Wrapper.astro_astro_type_script_index_0_lang.CWKz2Y_a.js"
P = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
P = {"amb": "0x5d6482", "dir": "0x8a93b5",
     "discs": ["0x3a4468", "0x4f6fae", "0x3f8f86", "0x3f8f86", "0x6a5fb0", "0x3a4468"], **P}
t = open(SRC, encoding="utf-8").read()
def rep(a, b):
    global t; assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
rep("dark:new at(4805795)", f"dark:new at({P['amb']})")
rep("dark:new at(6982121)", f"dark:new at({P['dir']})")
discs = "[" + ",".join(P["discs"]) + "]"
rep("this.model.toggleLight(e)};onEnterWorks01",
    f"this.model.toggleLight(e),e===\"dark\"?this.floor.group.children.forEach((h,c)=>h.material.color.setHex({discs}[c])):this.floor.setColor()}};onEnterWorks01")
t = t.replace('"/_assets/', '"./_assets/')  # relative URLs for GitHub Pages
open(DST, "w", encoding="utf-8").write(t); print("js ok", P)

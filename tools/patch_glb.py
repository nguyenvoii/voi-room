"""Recolor glTF materials by name by editing the GLB JSON chunk only (geometry/animation untouched).
usage: python patch_glb.py in.glb out.glb [name=#hex ...]   (no mapping = just list materials)"""
import sys, json, struct
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return [round(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4, 6) for x in c]
def srgb(l): return "#%02X%02X%02X" % tuple(round(255 * (x * 12.92 if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055)) for x in l[:3])
src, dst, *maps = sys.argv[1:]
data = open(src, "rb").read()
magic, ver, total = struct.unpack("<4sII", data[:12]); assert magic == b"glTF" and ver == 2
jlen, jtype = struct.unpack("<I4s", data[12:20]); assert jtype == b"JSON"
js = json.loads(data[20:20 + jlen]); rest = data[20 + jlen:]
mp = dict(m.split("=", 1) for m in maps)
for m in js.get("materials", []):
    pbr = m.setdefault("pbrMetallicRoughness", {})
    cur = pbr.get("baseColorFactor", [1, 1, 1, 1])
    tex = "tex" if "baseColorTexture" in pbr else "flat"
    if not mp: print("MAT", m.get("name"), srgb(cur), tex)
    elif m.get("name") in mp:
        pbr["baseColorFactor"] = lin(mp[m["name"]]) + [cur[3]]; print("SET", m["name"], srgb(cur), "->", mp[m["name"]], tex)
if mp:
    b = json.dumps(js, separators=(",", ":")).encode(); b += b" " * (-len(b) % 4)
    open(dst, "wb").write(struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(b) + len(rest)) + struct.pack("<I4s", len(b), b"JSON") + b + rest)

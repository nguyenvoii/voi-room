"""CDP harness: load site, optionally switch to dark, send real wheel events, screenshot at several scroll depths.
usage: cdp_scroll.py URL tag [dark] [depth1,depth2,...]"""
import subprocess, json, time, base64, sys, urllib.request, shutil
import websocket
BR = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
PROF = r"C:\Users\Voi\tmp-brave-cdp"; OUT = "C:/Users/Voi/my-room-blender/out"
URL, tag = sys.argv[1], sys.argv[2]; dark = "dark" in sys.argv[3:]
depths = [int(x) for x in (sys.argv[-1].split(",") if sys.argv[-1][0].isdigit() else "1200,3500,7500,12000".split(","))]
p = subprocess.Popen([BR, "--headless=new", "--remote-debugging-port=9333", f"--user-data-dir={PROF}", "--window-size=1440,900",
                      "--ignore-gpu-blocklist", "--enable-webgl", "--use-angle=d3d11", "--hide-scrollbars", "about:blank"],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    ws = None
    for _ in range(40):
        try:
            tabs = json.load(urllib.request.urlopen("http://127.0.0.1:9333/json/list", timeout=2))
            page = [t for t in tabs if t["type"] == "page"][0]; ws = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=30); break
        except Exception: time.sleep(0.5)
    assert ws; mid = [0]; errs = []
    def call(method, **params):
        mid[0] += 1; ws.send(json.dumps({"id": mid[0], "method": method, "params": params}))
        while True:
            m = json.loads(ws.recv())
            if m.get("method") == "Runtime.exceptionThrown": errs.append(str(m["params"]["exceptionDetails"].get("exception", {}).get("description", ""))[:200])
            if m.get("id") == mid[0]: return m.get("result", {})
    def pump(sec):
        ws.settimeout(0.5); end = time.time() + sec
        while time.time() < end:
            try:
                m = json.loads(ws.recv())
                if m.get("method") == "Runtime.exceptionThrown": errs.append(str(m["params"]["exceptionDetails"].get("exception", {}).get("description", ""))[:200])
            except Exception: pass
        ws.settimeout(30)
    def shot(name):
        r = call("Page.captureScreenshot", format="png"); open(f"{OUT}/{tag}_{name}.png", "wb").write(base64.b64decode(r["data"])); print("saved", f"{tag}_{name}")
    def wheel(total, step=120):
        for _ in range(total // step):
            call("Input.dispatchMouseEvent", type="mouseWheel", x=720, y=450, deltaX=0, deltaY=step); pump(0.03)
    call("Page.enable"); call("Runtime.enable")
    call("Emulation.setDeviceMetricsOverride", width=1440, height=900, deviceScaleFactor=1, mobile=False)
    call("Page.navigate", url=URL); pump(9)
    if dark: call("Runtime.evaluate", expression="document.querySelector('[data-js=theme-toggle-button]').click()"); pump(1.5)
    done = 0
    for d in depths:
        wheel(d - done); done = d; pump(2.5); shot(f"y{d}")
    print("ERRORS", errs[:5])
finally:
    subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True); time.sleep(1); shutil.rmtree(PROF, ignore_errors=True)

"""Rebuild the CSS from the pristine copy: palette A (light), deep-indigo dark palette, readable button text."""
SRC = "C:/Users/Voi/my-room-site/_resources/index.70Gwt324.orig.css"
DST = "C:/Users/Voi/my-room-site/_resources/index.70Gwt324.css"
t = open(SRC, encoding="utf-8").read()
def rep(a, b):
    global t; assert a in t, a; t = t.replace(a, b, 1)
rep("--color-pink: #eaa1ac", "--color-pink: #7ea6e0"); rep("--color-blue: #95abe5", "--color-blue: #b7a9e8"); rep("--color-green: #7bd0ad", "--color-green: #86cdb0")
rep(":root[data-theme=dark]{--color-bg: var(--color-navy);--color-text: var(--color-cream);--color-primary: var(--color-cream);--color-secondary: var(--color-cream);--color-tertiary: var(--color-cream);",
    ":root[data-theme=dark]{--color-bg: #1b2442;--color-text: var(--color-cream);--color-primary: #8fb6f2;--color-secondary: #8eddbf;--color-tertiary: #c3b8f5;")
# light mode: cream text on the pastel buttons is 1.7-2.3:1 -> dark text (5.1-6.9:1)
t += ":root:not([data-theme=dark]) ._body_kb769_13{color:var(--color-black)}"
# the hover-clone label peeked out above the text: clip exactly and slide the pair 130% instead of 100%
t += "._inner_kb769_46{clip-path:inset(0)}"
t += "._hoverClone_kb769_19 span{transform:translate3d(0,-130%,0)}"
t += "._link_kb769_1:hover ._text_kb769_16 span{transform:translate3d(0,130%,0)}"
open(DST, "w", encoding="utf-8").write(t); print("css ok")

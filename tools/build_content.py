"""Rebuild index.html text from index.orig.html with Phi's content. Per-letter spans keep the site's animation."""
import re, html
src = open("index.orig.html", encoding="utf-8").read()

def chars(text, start=0):
    out = []
    for i, ch in enumerate(text, start):
        out.append('<span style="width:0.3em"></span>' if ch == " " else f'<span style="--index:{i}">{html.escape(ch)}</span>')
    return "".join(out)

def sub1(pattern, repl, s, flags=re.S):
    new, n = re.subn(pattern, repl, s, count=1, flags=flags)
    assert n == 1, pattern
    return new

# ---- content (from Phi's portfolio / GitHub)
HERO = dict(greeting="Welcome to my room", title="Voi's Room", desc="Software Development Student", en=["NGUYEN VOI", "PORTFOLIO"])
ABOUT = [("A little about me",
          "I'm Nguyen Anh Phi, an IT student at FPT Polytechnic (2024–2027), based in Hanoi, Vietnam."),
         ("Things I enjoy",
          "I enjoy watching anime, playing electric guitar, listening to Japanese music, and reading light novels. Sword Art Online and its music are among my favourites. I also like cycling around Hanoi at night."),
         ("Skills & languages",
          "I work with Java, Spring Boot, React, Next.js, TypeScript, Tailwind CSS, and SQL. I speak Vietnamese natively and English at IELTS 6.0.")]
WORKS1 = ("Web projects", ["A selection of personal and collaborative projects, including Stayly, a boarding-house management system, a landing page for an insurance consultant, and an interactive portfolio built with GSAP."],
          "https://github.com/nguyenvoii", "View GitHub")
MUSIC = [("What I listen to", "I mostly listen to Japanese rock and anime soundtracks, especially music from Sword Art Online. My favourite artists include LiSA, ReoNa, Kenshi Yonezu, and DIAMOND DUST. unlasting by LiSA is my favourite song."),
         ("Playing guitar", "I play electric guitar in my free time, mostly learning anime songs and Japanese rock."),
         ("My gear", "You can find the guitars, equipment, and accessories I use on my Equipboard profile.")]
GEAR_URL, GEAR_TEXT = "https://equipboard.com/nguyen_voi", "View my gear"
CONTACT = ("Get in touch", ["Feel free to reach out if you'd like to discuss a project, share an idea, or simply say hello."],
           "mailto:phinath08326@gmail.com", "Email me")
FINALLY = ["Thanks for visiting my room."]
COPY = "&copy; 2026 Nguyen Voi. Original room design by bokoko33."

def block(h2, paras, link=None):
    s = f'<h2 class="_heading2_nnyah_41">{html.escape(h2)}</h2>\n'
    for p in paras: s += f'<p class="_text_nnyah_60">{html.escape(p)}</p>\n'
    return s + (link or "")

def relink(old_link, href, text):
    o = re.sub(r'href="[^"]*"', f'href="{html.escape(href)}"', old_link, count=1)
    o = re.sub(r'aria-label="[^"]*"', f'aria-label="{html.escape(text)}"', o, count=1)
    def runs(m):  # swap the run of letter spans (twice: normal + hover clone), then fix the icon index
        return chars(text)
    o = re.sub(r'(?:<span style="--index:\d+">[^<]*</span>)+', runs, o)
    o = re.sub(r'(<span class="_icon_kb769_63" style="--index:)\d+(")', rf'\g<1>{len(text)}\2', o)
    return o

out = src
# head / meta
out = sub1(r'<title>.*?</title>', '<title>Voi\'s Room</title>', out)
out = re.sub(r'content="かまぼこのへや"', 'content="Voi\'s Room"', out)
out = re.sub(r'content="かまぼこのポートフォリオサイトです。"', 'content="Nguyen Voi\'s personal portfolio."', out)
out = out.replace('<html lang="ja">', '<html lang="en">')
out = re.sub(r'<link rel="canonical"[^>]*>|<meta property="og:(url|image)"[^>]*>|<meta name="twitter:image"[^>]*>', '', out)

# hero
out = sub1(r'(<p class="_greeting_1vzy9_7" data-js="greeting">).*?(</p>)', lambda m: m.group(1) + chars(HERO["greeting"]) + m.group(2), out)
out = sub1(r'(<h1 class="_titleJa_1vzy9_8" data-js="title-ja">).*?(</h1>)', lambda m: m.group(1) + chars(HERO["title"]) + m.group(2), out)
out = sub1(r'(<p class="_desc_1vzy9_10" data-js="desc-ja">).*?(</p>)', lambda m: m.group(1) + chars(HERO["desc"]) + m.group(2), out)
lines = iter(HERO["en"])
out = re.sub(r'(<span class="_titleEnLine_1vzy9_9" data-js="title-en">).*?(</span>\s*</?)(?=\s*(?:<span class="_titleEnLine|</p>))',
             lambda m: m.group(1) + chars(next(lines)) + m.group(2), out, flags=re.S) if False else out
# title-en has nested spans, so rebuild both lines by splitting on the <p class="_titleEn..."> block
m = re.search(r'<p class="_titleEn_1vzy9_9">.*?</p>', out, flags=re.S)
en_block = '<p class="_titleEn_1vzy9_9">' + "".join(
    f'<span class="_titleEnLine_1vzy9_9" data-js="title-en">{chars(l)}</span>' for l in HERO["en"]) + "</p>"
out = out[:m.start()] + en_block + out[m.end():]

# sections: replace each content div, keeping its link markup
secs = re.split(r'(?=<section class="_section_)', out)
assert len(secs) == 6, len(secs)
link_tpl = re.search(r'<a .*?</a>', secs[2], re.S).group(0)   # pristine button markup (never relinked)
def content_div(sec, new_inner_fn):
    m = re.search(r'(<div class="_content_nnyah_28">)(.*?)(</div>\s*</section>)', sec, flags=re.S)
    link = re.search(r'<div class="_link_nnyah_90">.*?</div>\s*(?=</div>\s*</section>|$)', m.group(2), flags=re.S)
    old_link_html = None
    if link:
        old_link_html = re.search(r'<a .*?</a>', link.group(0), flags=re.S).group(0)
    return sec[:m.start()] + m.group(1) + new_inner_fn(old_link_html) + m.group(3) + sec[m.end():]
def wrap(a): return f'<div class="_link_nnyah_90">{a}</div>'

secs[1] = content_div(secs[1], lambda l: "".join(block(h, [p]) for h, p in ABOUT))
secs[2] = content_div(secs[2], lambda l: block(WORKS1[0], WORKS1[1], wrap(relink(l, WORKS1[2], WORKS1[3]))))
secs[3] = content_div(secs[3], lambda l: "".join(block(h, [p]) for h, p in MUSIC[:2]) + block(MUSIC[2][0], [MUSIC[2][1]], wrap(relink(link_tpl, GEAR_URL, GEAR_TEXT))))
secs[4] = content_div(secs[4], lambda l: block(CONTACT[0], CONTACT[1], wrap(relink(l, CONTACT[2], CONTACT[3]))))
# finally
secs[5] = sub1(r'(<p class="_text_akfz3_38">).*?(</p>)', lambda m: m.group(1) + "<br>".join(html.escape(x) for x in FINALLY) + m.group(2), secs[5])
secs[5] = sub1(r'(<p class="_copyright_akfz3_24">).*?(</p>)', lambda m: m.group(1) + COPY + m.group(2), secs[5])
final = "".join(secs)
# GitHub Pages serves under /voi-room/, so no root-absolute URLs
final = final.replace('"/_assets/', '"./_assets/').replace('"/_resources/', '"./_resources/')
final = re.sub(r'<link rel="icon"[^>]*>', '', final)
open("index.html", "w", encoding="utf-8").write(final)
print("ok", len("".join(secs)))

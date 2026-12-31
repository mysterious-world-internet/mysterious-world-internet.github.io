# -*- coding: utf-8 -*-
import base64, json, zlib, io

PAYLOAD = json.loads(zlib.decompress(base64.b64decode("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")).decode("utf-8"))
p = "gen.py"
s = io.open(p, encoding="utf-8").read()

def once(old):
    c = s.count(old)
    if c != 1:
        raise SystemExit("marker count %d: %s" % (c, old[:70]))

once("POSTS = [\n")
s = s.replace("POSTS = [\n", "POSTS = [\n" + PAYLOAD["posts_insert"], 1)

anchor = "ALL_POSTS = sorted(POSTS, key=lambda p: p[0], reverse=True)\n"
once(anchor)
s = s.replace(anchor, anchor + PAYLOAD["p_helper"], 1)

a = s.index('<section aria-labelledby="h-latest">')
b = s.index('<section aria-labelledby="h-links">', a)
s = s[:a] + PAYLOAD["home_latest"] + s[b:]

a = s.index("# ---------------------------------------------------------------- topics")
b = s.index("# ---------------------------------------------------------------- accessibility", a)
s = s[:a] + PAYLOAD["topics_block"] + s[b:]

a = s.index('<li>{ext(POSTS[0][3], POSTS[0][1]')
b = s.index('</ul>', a) + len('</ul>')
s = s[:a] + PAYLOAD["reports_block"] + s[b:]

a = s.index('{card("Phishing क्या है?"')
b = s.index('</ul></section>', a) + len('</ul></section>')
s = s[:a] + PAYLOAD["study_cards"] + s[b:]

io.open(p, "w", encoding="utf-8").write(s)
print("patched gen.py", len(s))

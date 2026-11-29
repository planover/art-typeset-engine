# -*- coding: utf-8 -*-
"""Q40 逐字断言：md 文档《醒与悟2.0.md》锚点 sec-144 段1『先解决后总结』。
无编号、无 OCR 损坏，全文逐字保留。
"""
from pathlib import Path
import re, sys

sys.path.insert(0, r"C:\Users\admin\Documents\tietuai")
from art_typeset import spec  # noqa: E402

MD = Path(r"C:\Users\admin\Documents\tietu\醒与悟2.0.md")
s = MD.read_text(encoding="utf-8")
parts = re.split(r"<a id=\"(sec-\d+)\"></a>\s*\n#{1,4}\s*(.+?)\n", s)
flat = ""
for k in range(1, len(parts), 3):
    if parts[k] == "sec-144":
        flat = parts[k + 2].split("<a id=")[0].strip()
        break
if not flat:
    print("FAIL: md 文档 2.0 未找到 sec-144")
    sys.exit(1)

SEG = ("无论发生任何突发事情，记住六字真言，<a>先解决后总结</a>！"
       "不是先去跟别人争谁对谁错。"
       "先把眼前的事解决完，再回头复盘总结。"
       "不要说之前谁做的不对，只说接下来怎么做才对。"
       "因为人都不喜欢也不愿意承认自己有错。"
       "永远是<a>先去解决</a>，然后再去解释。")

BODY_LINES = [
    "无论发生任何突发事情，记住六字真言，",
    "<a>先解决后总结</a>！",
    "不是先去跟别人争谁对谁错。",
    "先把眼前的事解决完，再回头复盘总结。",
    "不要说之前谁做的不对，",
    "只说接下来怎么做才对。",
    "因为人都不喜欢也不愿意承认自己有错。",
    "永远是<a>先去解决</a>，然后再去解释。",
]
BODY = "|".join(BODY_LINES)
CLEAN_SEG = SEG.replace("<a>", "").replace("</a>", "")

def die(msg):
    print("FAIL:", msg)
    sys.exit(1)

src_seg = flat.split("\n\n")[1]
if re.sub(r"\s+", "", src_seg) != re.sub(r"\s+", "", CLEAN_SEG):
    die("摘录段与 sec-144 段1 不全等：\n%s\n%s" % (src_seg, CLEAN_SEG))
stripped = BODY.replace("<a>", "").replace("</a>", "").replace("|", "")
if stripped != CLEAN_SEG:
    die("BODY 去标签后与摘录段不全等")
if not CLEAN_SEG.endswith("。"):
    die("摘录未收在原文句号")
hits = [w for w in spec.BAD_WORDS if w in CLEAN_SEG]
if hits:
    die("敏感词命中：%s" % hits)
for i, line in enumerate(BODY_LINES, 1):
    plain = line.replace("<a>", "").replace("</a>", "")
    if plain[0] in spec.PUNCT_LINE_START_BAN:
        die("第%d行行首收尾标点：%s" % (i, plain[0]))
    if plain[-1] in spec.PUNCT_LINE_END_BAN:
        die("第%d行行尾起始标点：%s" % (i, plain[-1]))

accent = ["先解决后总结", "先去解决"]
accent_chars = sum(len(x) for x in accent)
body_chars = len(re.sub(r"[，。、；：？！]", "", CLEAN_SEG))
print("OK 逐字断言 6/6")
print("文档 2.0｜锚点 sec-144 段1｜篇名: 第三节解除焦虑的锦素")
print("摘录字数(含标点):", len(CLEAN_SEG), " 去标点:", body_chars)
print("强调:", accent, "共", accent_chars, "字  粗估占比 %.2f%%" % (100 * accent_chars / body_chars))
print("正文行:", len(BODY_LINES))
print("段:", CLEAN_SEG)
Path(r"C:\Users\admin\Documents\tietu\.workbuddy-ai\tmp\route2\q40_flat.txt").write_text(flat, encoding="utf-8")

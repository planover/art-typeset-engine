# -*- coding: utf-8 -*-
"""生成 Q40 / 第 108 张配方。文案：md 文档《醒与悟2.0.md》锚点 sec-144 段1 111 字。"""
from pathlib import Path
import json

ROOT = Path(r"C:\Users\admin\Documents\tietuai\art_typeset\presets")
TMP = Path(r"C:\Users\admin\Documents\tietu\.workbuddy-ai\tmp\route2")

SEG = ("无论发生任何突发事情，记住六字真言，先解决后总结！"
       "不是先去跟别人争谁对谁错。"
       "先把眼前的事解决完，再回头复盘总结。"
       "不要说之前谁做的不对，只说接下来怎么做才对。"
       "因为人都不喜欢也不愿意承认自己有错。"
       "永远是先去解决，然后再去解释。")

BODY = ("无论发生任何突发事情，记住六字真言，|"
        "<a>先解决后总结</a>！|"
        "不是先去跟别人争谁对谁错。|"
        "先把眼前的事解决完，再回头复盘总结。|"
        "不要说之前谁做的不对，|"
        "只说接下来怎么做才对。|"
        "因为人都不喜欢也不愿意承认自己有错。|"
        "永远是<a>先去解决</a>，然后再去解释。")

EN = ("Whatever happens, remember the six-word rule: solve first, review later. Don't start by "
      "arguing over who was wrong. Deal with what's in front of you, then look back and learn. "
      "Don't say what someone did wrong — say what will make things right. People rarely want "
      "to admit they were at fault. Always solve first, explain later.")

ROLES = ["title"] + ["body%d" % i for i in range(1, 9)] + ["en%d" % i for i in range(1, 5)] + ["credit"]
SLICE = [1, 9]
ARTIST = "托马斯·韦克（Thomas Wyck, 1616–1677）"; PAINTING = "厨房内景"; YEAR = "17世纪"; MEDIUM = "布面油画"
COLLECTION = "沃尔特斯艺术博物馆藏"; LICENSE = "Public domain（PD-old-auto-expired，1677 年卒）"
CREDIT = "原作 %s《%s》%s · %s" % (ARTIST, PAINTING, YEAR, MEDIUM)
DARK = True

PARAMS = {
    "title_font": "hei", "body_font": "sans", "en_font": "inter", "credit_font": "kai",
    "inline_accent": "<a>", "accent_underline": "1:9:168,52,32:200", "accent_fill": "168,52,32",
    "fill": "18,16,14" if not DARK else "244,236,212",
    "en_fill": "26,22,18" if not DARK else "232,224,200",
    "credit_fill": "28,24,20" if not DARK else "226,216,190",
    "pos": "top", "align": "center", "x_shift": "0", "y_shift": "40", "wrap": "0",
    "block_width": "80%", "en_width": "1240",
    "title_size": "82", "body_size": "34", "en_size": "26", "credit_size": "21",
    "title_gap": "30", "en_gap": "18", "credit_gap": "26",
    "title_lh": "1.16", "line_gap": "1.20", "scrim": "0", "text_grain": "0.05", "grain": "0.0",
    "body_align": "left", "title_align": "center",
}

data = {
    "id": "Q40", "no": 108, "title": "先解决后总结",
    "body": BODY, "en": EN, "credit": CREDIT,
    "source": {"doc": "醒与悟2.0.md", "anchor": "sec-144", "page": 144,
               "segments": [SEG], "flat_text": (TMP / "q40_flat.txt").read_text(encoding="utf-8")},
    "meta": {
        "essay": "第三节解除焦虑的锦素 · 段1", "artist": ARTIST, "painting": PAINTING,
        "year": YEAR, "medium": MEDIUM, "collection": COLLECTION, "license": LICENSE,
        "layout": ("暗底浅字＋文字压上半幅极净暗背景（y200–600 中位 31–32、std 3–6 系列最净），"
                   "R-B=15 色相安全不撞强调识别；下半厨房内景——『先解决后总结』的务实气质："
                   "先把手边的事做完，再回头整理；不争对错、只解决问题；"
                   "黑体标题＋思源黑正文八行按标点手工断行＋Inter 英文＋霞鹜文楷款识四体混排；"
                   "与 Q39 夏尔丹极简静物区分：本张厨房场景有人间烟火、人物更多"), "accent": "绛朱 168,52,32 ＋ 1px 发丝下划线",
        "score": 0, "final_png": "", "draft": "v1",
        "band_roles": ROLES, "body_band_slice": SLICE,
    },
    "params": PARAMS,
    "pdca": {
        "go": ("2.0 文档到 sec-146 已尽。从 md 文档《醒与悟2.0.md》锚点 sec-139 起扫末段候选："
               "sec-139 放弃做好人（与 Q34 撞链）、sec-140 谈钱花钱（与 Q37 撞）、"
               "sec-141 独处/能力导向（与 Q36 撞）、sec-142 向内求升值（与 Q38 近）、"
               "sec-143 看开婚姻朋友（关系链撞）、sec-145 嫉妒别人（与 Q39 情绪主题近）、"
               "sec-146 无用情绪（与 Q39 近）整篇跳过；"
               "sec-144 段1「先解决后总结」111 字定稿（无编号无 OCR 损坏，逐字保留），断言 6/6"),
        "see": {}, "think": "", "iterations": 0, "score": 0, "final_png": "",
    },
}
out = ROOT / "q40.json"
out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("配方:", out, "| body:", len(SEG), "字 | en:", len(EN.split()), "词")

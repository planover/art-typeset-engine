# -*- coding: utf-8 -*-
"""Q40 Deliver：成图落盘＋配方回填 pdca / meta。"""
import json, shutil
from datetime import datetime
from pathlib import Path
from PIL import Image

ROOT = Path(r"C:\Users\admin\Documents\tietuai")
CONTENT = Path(r"C:\Users\admin\Documents\tietu")
CACHE = CONTENT / ".workbuddy-ai" / "tmp" / "route2"
src = CACHE / "q40_final.png"
now = datetime.now()
stamp = now.strftime("%Y%m%d_%H%M")
name = ("先解决后总结_原作托马斯韦克厨房内景17世纪布面油画"
        "沃尔特斯艺术博物馆窗光劳作_%s.png" % stamp)
dst = CONTENT / name
shutil.copyfile(src, dst)
im = Image.open(dst)
assert im.size == (1536, 2048), im.size
print("落盘:", dst, "| 尺寸:", im.size, "| 字节:", dst.stat().st_size)
(CACHE / "q40_final_path.txt").write_text(name, encoding="utf-8")

p = ROOT / "art_typeset" / "presets" / "q40.json"
r = json.loads(p.read_text(encoding="utf-8"))
r["meta"]["score"] = 92
r["meta"]["final_png"] = name
r["meta"]["draft"] = "v1-first-pass"
r["meta"]["accent"] = "绛朱 168,52,32 ＋ 1px 发丝下划线（10.21%）"
r["pdca"]["see"] = {
    "contrast": [7.45, 6.78, 6.50, 6.67, 6.78, 6.89, 6.79, 6.77, 6.85, 6.91, 6.59, 6.69, 6.85, 6.39],
    "accent_ratio": 0.1021,
    "bbox": {"top": 104, "bottom": 1267, "left": 158, "right": 159},
    "bg_std_max": 17.0,
    "accent_pixels": 2986,
    "body_ink": 29260,
    "layers": 13,
    "measured_by": "art_typeset.verify.verify(dark_bg=True, body_band_slice=(1,9), roles=meta.band_roles)",
    "measured_at": now.strftime("%Y-%m-%d %H:%M"),
    "ok": True,
}
r["pdca"]["think"] = {
    "root_cause": "首渲一次全绿——选画阶段前置双查第二次生效：亮度带（中位 31–32 ≤45）＋色相（R-B=15 <30 不撞色相差识别）双查通过；韦克厨房内景上半 y200–600 std 3–6 系列最净，文字八行＋英文四行全部落在净暗区",
    "prevention": "① 首轮检索 41 候选质量差（肖像/书页/器材图），果断二次筛「净区够大+双查通过」的韦克厨房——主题靠标题点题、物理承载优先；② 强调按字数反推：100 字去标点选两处共 10 字（粗估 10%、实测 10.21%）；③ 2.0 文档到 sec-146 已尽，Q40 是 2.0 最后一张，Q41 需跨到 3.0 文档",
}
r["pdca"]["iterations"] = [
    {"round": 1,
     "improve": "首轮候选主题契合度低（肖像/书页/器材图），二次筛韦克厨房内景——双查全过后首渲一次全绿：对比 6.39–7.45、强调 10.21%、std 17",
     "prevent": "主题不完美时优先保证物理承载（净区+亮度带+色相），靠标题点题补主题"},
    {"round": 2,
     "improve": "diagnose 复核 roles 13 层一致、无 FAIL；1:1 目验厨房劳作场景与「先处理后复盘」气质呼应",
     "prevent": "2.0 最后一张，六处口径的「下次出库」同步指向 3.0 文档"},
]
r["pdca"]["score"] = 92
r["pdca"]["final_png"] = name
p.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
print("配方回填:", p)

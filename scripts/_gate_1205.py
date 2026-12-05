# -*- coding: utf-8 -*-
"""2026-12-05 使领馆看板 7 项门禁自检"""
import re, json
from collections import Counter

S = open("diplomatic-affairs.html", encoding="utf-8").read()
G = open("gh-pages/diplomatic-affairs.html", encoding="utf-8").read()
d = json.load(open("data/diplomatic-affairs.json", encoding="utf-8"))
mods = d["modules"]
keys = ["personnel", "consuls", "visits", "us_china"]
cnt = {k: len(mods[k]["items"]) for k in keys}
total = sum(cnt.values())
print("① 模块计数:", cnt, "| 合计", total, "| data_summary 一致:",
      d["data_summary"] == {"外交代表人事变化": f"{cnt['personnel']}项", "驻沪穗总领事人事": f"{cnt['consuls']}项",
                            "高级官员访华": f"{cnt['visits']}项", "中美互动": f"{cnt['us_china']}项"})

badges = re.findall(r'ev-badge (upcoming|ongoing|completed)"', S)
c = Counter(badges)
print("② 徽标:", dict(c), "| 合计", len(badges), "| 等于条目数:", len(badges) == total)

placeholder = ["此处", "待补充", "暂无内容", "TODO", "lorem", "XXX", "待完善", "待回填"]
hits = {p: S.count(p) for p in placeholder if S.count(p)}
print("③ 不合格占位词:", hits if hits else 0)

print("④ markdown 星号强调:", S.count("**"))

BL = ["toutiao.com", "163.com", "sohu.com", "so.html5.qq.com", "hongkongdaily", "gzylhyzx", "laserfair"]
bl = {b: S.count(b) for b in BL if S.count(b)}
print("⑤ 聚合站与自媒体域名:", bl if bl else 0)

print("⑥ 免责声明:", 'class="disclaimer"' in S, "| 次数", S.count('class="disclaimer"'))
print("⑦ IRA-NAV root:", S.count("IRA-NAV"), "| gh-pages:", G.count("IRA-NAV"))

print("  条目卡片 ev-header:", len(re.findall(r'class="ev-header"', S)),
      "| &amp;nbsp;:", S.count("&amp;nbsp;"), "| 裸 &nbsp;:", S.count("&nbsp;"),
      "| >None<:", S.count(">None<"))
ids = [e.get("id") for k in keys for e in mods[k]["items"]]
print("  重复 ID:", [x for x, n in Counter(ids).items() if n > 1] or 0)
titles = [e.get("headline", "")[:30] for k in keys for e in mods[k]["items"]]
print("  重复标题前30字:", [x for x, n in Counter(titles).items() if n > 1] or 0)
print("  无 phase 条目:", [e.get("id") for k in keys for e in mods[k]["items"] if not e.get("phase")] or 0)
print("  空 position 悬空符:", len(re.findall(r'ev-person-title">[^<]*· </span>', S)))
print("  未确认条目:", [e.get("id") for k in keys for e in mods[k]["items"] if e.get("confirmed") is False] or 0)

allurls = [u for k in keys for e in mods[k]["items"] for u in (e.get("urls") or [])]
dup = [x for x, n in Counter(allurls).items() if n > 1]
print("  重复 URL:", dup or 0)

for p in ["图斯克", "瓦德富尔", "第九轮中德外交与安全战略对话", "布雷默", "共同巡展", "郑州—卢森堡",
          "Diego Hernán Boriosi", "Connected Vehicle Security Act of 2026", "45%", "拉夫罗夫",
          "科技铁幕", "第81届联合国大会"]:
    print(f"  短语「{p}」:", S.count(p))

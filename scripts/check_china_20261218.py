# -*- coding: utf-8 -*-
"""国内看板后处理自检 2026-12-18"""
import json, re, hashlib
from collections import Counter

d = json.load(open("data/china-news.json", encoding="utf-8"))
bak = json.load(open("data/china-news.json.bak1218-pre", encoding="utf-8"))
TODAY = "2026-12-18"
items = d["archive"][TODAY]
fail = []

print("="*60)
print(f"今日版面 {TODAY}: {len(items)} 条")
print("="*60)

# 1 字段完整
for i, x in enumerate(items):
    for k in ["source","date","url","title","category","summary"]:
        if not x.get(k):
            fail.append(f"[字段缺失] #{i} {x.get('title','?')[:20]} 缺 {k}")

# 2 标题长度
for x in items:
    if len(x.get("title","")) < 8:
        fail.append(f"[短标题] {x['title']}")

# 3 摘要长度与裸实体
for x in items:
    s = x.get("summary","")
    if len(s) < 60:
        fail.append(f"[短摘要{len(s)}] {x['title'][:24]}")
    if "&nbsp;" in s or "&amp;nbsp;" in s or "&#" in s or "&ldquo;" in s:
        fail.append(f"[裸实体] {x['title'][:24]}")
    if "官方信源" in s and "发布" in s and len(s) < 70:
        fail.append(f"[模板摘要] {x['title'][:24]}")

# 4 日期与归档窗口
for x in items:
    ca = x.get("collectedAt","")
    if TODAY not in ca:
        fail.append(f"[collectedAt异常] {x['title'][:24]} = {ca}")
    if x.get("date","") < "2026-12-17":
        fail.append(f"[date<昨天] {x['title'][:24]} = {x['date']}")

# 5 重复URL/标题
urls = [x.get("url","") for x in items]
titles = [x.get("title","") for x in items]
durl = [u for u in set(urls) if urls.count(u)>1]
dtit = [t for t in set(titles) if titles.count(t)>1]
if durl: fail.append(f"[重复URL] {durl}")
if dtit: fail.append(f"[重复标题] {dtit}")

# 6 跨期URL交集
hist_urls = set()
for dt, arr in d["archive"].items():
    if dt == TODAY: continue
    for x in arr: hist_urls.add(x.get("url",""))
cross = [u for u in urls if u in hist_urls]
if cross: fail.append(f"[跨期URL] {cross}")

# 7 gov.cn要闻分数合规（分类最高档）
CAT_MAX = {"元首动态":100,"高层动态":95,"重要会议":88,"人事任免":87,
           "部委动态":88,"政策发布":80,"经贸动向":85}
for x in items:
    if x.get("source") == "中国政府网·要闻":
        cat = x["category"]
        need = CAT_MAX.get(cat, 0)
        if x["priority_score"] < need:
            fail.append(f"[gov要闻分数不足] {x['title'][:24]} {x['priority_score']}<{need}({cat})")

# 8 历史版面未被改动（内容集合哈希）
print("\n历史版面内容哈希比对：")
for dt in sorted(d["archive"].keys()):
    if dt == TODAY: continue
    def h(obj):
        import hashlib
        s = "|".join(sorted((x.get("url","") if isinstance(x,dict) else str(x)) for x in obj))
        return hashlib.md5(s.encode()).hexdigest()[:8]
    h1 = h(d["archive"][dt]); h2 = h(bak["archive"][dt]) if dt in bak["archive"] else "N/A"
    mark = "OK" if h1==h2 else "!!! 改变"
    print(f"  {dt}: {h1} vs 初抓 {h2}  {mark}")
    if h1 != h2: fail.append(f"[历史版面被改] {dt}")

# 9 分布统计
print("\n分类:", dict(Counter(x["category"] for x in items)))
print("分数:", dict(Counter(x["priority_score"] for x in items)))
hi = sum(1 for x in items if x["priority_score"]>=85)
print(f"≥85: {hi}/{len(items)} = {hi/len(items)*100:.0f}%")
print(f"100分元首: {sum(1 for x in items if x['priority_score']==100)}")
print(f"zaobao条目: {sum(1 for x in items if '早报' in x['source'])}")
print(f"tv.cctv视频页: {sum(1 for x in items if 'tv.cctv' in x['url'])}")
print(f"stats.totalArticles={d['stats']['totalArticles']} (should = {sum(len(v) for v in d['archive'].values())})")

# 10 逐条列出
print("\n最终条目：")
for i, x in enumerate(items):
    print(f"  [{i}] P{x['priority_score']} {x['category']:5s} {x['date']} {x['source']:12s} {x['title'][:40]}")

print("\n" + "="*60)
if fail:
    print(f"发现问题 {len(fail)} 项：")
    for f in fail: print("  X", f)
    sys_exit = 1
else:
    print("全部自检通过 ✓")
    sys_exit = 0
import sys
sys.exit(sys_exit)

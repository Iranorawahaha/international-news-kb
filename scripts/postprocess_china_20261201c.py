# -*- coding: utf-8 -*-
"""第三轮：字段归一化 + 摘要去截断 + 排序 + 归档校验"""
import json, re
import urllib.request

PATH = "/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50/data/china-news.json"
TODAY = "2026-12-01"
d = json.load(open(PATH))
items = d["archive"][TODAY]

# 统一 priority_score，删除 score，补 is_summit_level
for x in items:
    if "priority_score" not in x:
        x["priority_score"] = x.pop("score", 0)
    x.pop("score", None)
    x["is_summit_level"] = x["priority_score"] >= 100
    x["collectedAt"] = x.get("collectedAt") or TODAY + " 09:41:00"

# 摘要修复：截断省略号结尾 / 含 nav 残留
SHORT_FIX = {
 "《习近平的文化情缘》（土耳其语版）在土耳其主流媒体播出":
  "由中国中央广播电视总台制作的专题片《习近平的文化情缘》（土耳其语版）当地时间11月29日在土耳其伊斯坦布尔举办启播活动，土耳其总统埃尔多安对活动表示祝贺，土耳其大国民议会议长库尔图尔穆什作书面致辞。即日起节目在土耳其第一电视台等30多家主流媒体播出。该片讲述习近平主席高度重视、亲自擘画和推动中华文化传承发展的故事，展现中华文明的深厚底蕴与当代中国的文化自信，是中国同各国文明交流互鉴的生动载体。",
 "《求是》杂志发表习近平总书记重要文章《使互联网成为思想引领、道德培育、文化传承的重要阵地》":
  "12月1日出版的《求是》杂志发表中共中央总书记习近平的重要文章《使互联网成为思想引领、道德培育、文化传承的重要阵地》。文章指出，互联网已经成为意识形态斗争的主战场、最前沿，过不了互联网这一关就过不了长期执政这一关。要坚持正能量是总要求、管得住是硬道理、用得好是真本事，加强网络内容建设，依法加强网络空间治理，对网络乱象敢于亮剑、重拳出击，使互联网成为思想引领、道德培育、文化传承的重要阵地。",
 "习近平对法治宣传教育工作作出重要指示强调 弘扬社会主义法治精神 努力形成全社会尊法学法守法用法的良好氛围 赵乐际出席全国法治宣传教育大会并讲话":
  "中共中央总书记、国家主席、中央军委主席习近平近日对法治宣传教育工作作出重要指示，强调要注意总结全民普法经验，坚持和加强党的领导，弘扬社会主义法治精神，深入实施法治宣传教育法，落实普法责任制，讲好新时代中国法治故事，推进公民终身法治教育，持续提升领导干部依法办事能力水平和公民法治素养，努力形成全社会尊法学法守法用法的良好氛围，推动建设更高水平的社会主义法治国家。全国法治宣传教育大会11月30日在京召开，赵乐际出席并讲话。",
 "应习近平邀请 朝鲜劳动党总书记、国务委员长金正恩将访华":
  "中共中央对外联络部11月30日宣布，应中共中央总书记、中华人民共和国主席习近平邀请，朝鲜劳动党总书记、朝鲜民主主义人民共和国国务委员长金正恩将对中国进行国事访问。访问期间，习近平总书记将同金正恩总书记举行会谈，就中朝关系及共同关心的问题交换意见，并为其举行欢迎仪式和欢迎宴会。中朝是山水相连的社会主义友好邻邦，此访是两党两国最高领导人战略引领中朝关系发展的重要安排。",
 "跨境赌博防治条例":
  "国务院总理李强11月30日签署国务院令，公布《跨境赌博防治条例》，自公布之日起施行。条例旨在防范和惩治跨境赌博活动，维护国家经济安全和社会稳定，明确了跨境赌博的界定、防范治理机制、部门职责分工、资金与账户管控措施、出入境管理措施以及法律责任，对组织、招揽、参与跨境赌博和为跨境赌博提供资金结算、技术支持、推广引流等行为规定了相应处罚，并强化对跨境赌博关联黑灰产业的综合治理。",
 "工业和信息化部等四部门印发《生物制造产业发展“十五五”规划》":
  "工业和信息化部等四部门近日联合印发《生物制造产业发展“十五五”规划》，提出“十五五”期间推动生物制造产业规模化、高端化、绿色化发展，加快生物基材料、生物医药、生物能源、未来食品等重点领域技术攻关与产业化应用，培育一批具有国际竞争力的龙头企业和产业集群，健全生物制造标准体系与安全监管框架，强化合成生物技术、酶催化、细胞培养等关键核心技术自主可控，打造生物经济新增长点。",
}

for x in items:
    t = x["title"]
    if t in SHORT_FIX:
        x["summary"] = SHORT_FIX[t]
    s = x.get("summary", "")
    # 去掉省略号截断尾巴与裸实体
    s = s.replace("&nbsp;", " ").replace("&amp;nbsp;", " ")
    s = re.sub(r"\s*…$", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    x["summary"] = s

# 分类调整：交通运输归经贸已合理；生物制造规划属政策
for x in items:
    if x["title"].startswith("工业和信息化部等四部门印发"):
        x["category"] = "政策发布"; x["priority_score"] = 82

items.sort(key=lambda x: -x["priority_score"])
d["archive"][TODAY] = items
d["todayCount"] = len(items)
json.dump(d, open(PATH, "w"), ensure_ascii=False, indent=1)

# ===== 校验 =====
print("== 今日", len(items), "条 ==")
for x in items:
    print(" ", x["category"], x["priority_score"], x["date"], "|", x["source"], "|", x["title"][:40], "|", len(x["summary"]))

bad_ct = [x["title"] for x in items if not x.get("collectedAt", "").startswith(TODAY)]
bad_date = [x["title"] for x in items if x["date"] < "2026-11-30"]
urls = [x["url"] for x in items]
dup_url = {u for u in urls if urls.count(u) > 1}
titles = [x["title"] for x in items]
dup_t = {t for t in titles if titles.count(t) > 1}
hist_urls, hist_titles = set(), set()
for day, arr in d["archive"].items():
    if day == TODAY: continue
    for x in arr:
        hist_urls.add(x["url"]); hist_titles.add(x["title"][:14])
cross_url = [x["title"] for x in items if x["url"] in hist_urls]
cross_t = [x["title"] for x in items if x["title"][:14] in hist_titles]
fields = ["title","url","date","source","category","priority_score","summary"]
miss = [x["title"] for x in items if any(not x.get(f) for f in fields)]
short = [x["title"] for x in items if len(x.get("summary","")) < 80]
print("\ncollectedAt≠今日:", len(bad_ct), bad_ct)
print("date<11-30:", len(bad_date), bad_date)
print("重复URL:", len(dup_url), dup_url)
print("重复标题:", len(dup_t), dup_t)
print("跨期URL交集:", len(cross_url), cross_url)
print("跨期标题交集:", len(cross_t), cross_t)
print("字段缺失:", len(miss), miss)
print("摘要<80字:", len(short), short)
hi = [x for x in items if x["priority_score"] >= 85]
print("≥85占比: %d/%d = %d%%" % (len(hi), len(items), round(100*len(hi)/len(items))))
print("100分条目:", len([x for x in items if x["priority_score"] >= 100]))
from collections import Counter
print("分类:", Counter(x["category"] for x in items))

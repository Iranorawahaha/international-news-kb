#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""国内重大新闻看板 AI 后处理定稿 2026-12-28"""
import json
from collections import Counter
from datetime import datetime

P = "/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50/data/china-news.json"
TODAY = "2026-12-28"
YESTERDAY = "2026-12-27"
NOW = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

d = json.load(open(P, encoding="utf-8"))
items = d["archive"][TODAY]
assert len(items) == 25, len(items)

# 保留：中央军委表彰(2)、商务部对美贸易壁垒调查答记者问(7)
KEEP_IDX = [2, 7]
kept = [dict(items[i]) for i in KEEP_IDX]
deleted = [items[i] for i in range(len(items)) if i not in KEEP_IDX]

MODS = {
    2: {
        "summary": "中央军委日前印发《关于表彰全军装备保障先进单位和先进个人的通报》，对10个先进单位、20名先进个人予以表彰。通报指出，近年来全军部队坚持以习近平新时代中国特色社会主义思想为指导，深入贯彻习近平强军思想和新时代军事战略方针，坚持用新时代政治建军方略引领装备保障事业发展，牢固树立战斗力标准，有效履行新时代人民军队使命任务，涌现出一大批在装备保障一线努力奋斗、甘于奉献、勇攀高峰的先进典型。通报要求，受到表彰的单位和个人要珍惜荣誉、再接再厉，全军部队和广大官兵要以他们为榜样，聚焦实现建军一百年奋斗目标，刻苦钻研装备保障技术，不断提升装备保障能力，为把人民军队全面建成世界一流军队提供强大的装备保障支撑。",
    },
    7: {
        "category": "部委动态",
        "priority_score": 88,
        "summary": "商务部新闻发言人12月27日就对美两起贸易壁垒调查有关情况答记者问。发言人称，针对美相关对华两起301调查，商务部于今年3月27日宣布对等发起两起贸易壁垒调查，针对美国“破坏全球产供链”和“阻碍绿色产品贸易”两项做法，并于9月27日延期3个月至12月27日。立案后，商务部依照《中华人民共和国对外贸易法》和《对外贸易壁垒调查规则》有关规定，公平、公正、公开地开展调查。截至目前，两案调查已如期完成，商务部已依法得出最终调查结论，将适时公布。这是中方在中美经贸摩擦中依法启动对等调查的重要节点，后续措施取决于最终结论的公开发布。",
    },
}

for idx, patch in MODS.items():
    assert any(x["title"] == items[idx]["title"] for x in kept), idx
    for x in kept:
        if x["title"] == items[idx]["title"]:
            x.update(patch)
            break

ADDED = [
    {
        "title": "江西省委原常委任珠峰接受中央纪委国家监委纪律审查和监察调查",
        "source": "新华社",
        "date": "2026-12-27",
        "url": "https://www.news.cn/legal/20261227/c39cd5130fda453dbb6cd4478145c0e6/c.html",
        "category": "人事任免",
        "priority_score": 87,
        "is_summit_level": False,
        "summary": "中央纪委国家监委网站12月27日发布消息，江西省委原常委任珠峰涉嫌严重违纪违法，目前正接受中央纪委国家监委纪律审查和监察调查。公开简历显示，任珠峰生于1970年9月，曾任中国五矿副总经理，后任江西省委常委、副省长，2023年起任江西省委常委、常务副省长，2026年11月辞去江西省副省长职务，一个多月后官宣被查。此案是2026年末省级党委原常委级干部被查的又一案例，显示反腐败斗争持续向纵深推进，对离职、转岗干部的纪律审查不因岗位变动而中止。",
        "collectedAt": NOW,
    },
    {
        "title": "2026年1—11月份全国规模以上工业企业利润增长14.8%",
        "source": "中国政府网",
        "date": "2026-12-27",
        "url": "https://www.gov.cn/lianbo/202612/content_7089787.htm",
        "category": "经贸动向",
        "priority_score": 72,
        "is_summit_level": False,
        "summary": "国家统计局12月27日发布数据显示，1至11月份全国规模以上工业企业实现利润总额74548.5亿元，同比增长14.8%；11月份单月利润同比增长4.9%。从三大门类看，采矿业利润同比增长38.3%，制造业增长16.4%，电力、热力、燃气及水生产和供应业下降17.6%。电子行业对利润增长带动作用明显，1至11月份利润同比增长1.0倍，拉动全部规上工业企业利润增长10.0个百分点；规模以上高技术制造业、装备制造业利润同比分别增长51.3%、18.8%，分别拉动增长10.1个和7.4个百分点。同期工业企业每百元营业收入中的成本为85.08元，同比下降0.36元，营业收入利润率5.68%，同比提高0.41个百分点。",
        "collectedAt": NOW,
    },
    {
        "title": "全球首个核能与石化大规模耦合项目一期工程建设全面铺开",
        "source": "央视新闻",
        "date": "2026-12-27",
        "url": "https://ysxw.cctv.cn/article.html?toc_style_id=feeds_default&item_id=8649492045451815302&channelId=1119",
        "category": "部委动态",
        "priority_score": 85,
        "is_summit_level": False,
        "summary": "12月27日，中核集团江苏徐圩核能供热发电厂一期工程2号机组“华龙一号”核岛第一罐混凝土浇筑启动，机组建设全面进入主体施工阶段，标志着这一全球首个核能与石化产业大规模耦合项目一期工程建设全面铺开，正式迈入双堆型、多机组并行建设新阶段。项目一期规划建设2台“华龙一号”压水堆和1台“炽龙一号”高温气冷堆，1号、3号机组已分别于今年1月、11月启动主体工程，成为首个实现三台机组同年启动建设的项目。建成投产后年供应工业蒸汽3250万吨、最大发电量超115亿度，每年可减少燃用标准煤726万吨、减排二氧化碳1960万吨，为连云港万亿级石化产业集群提供稳定零碳热源。",
        "collectedAt": NOW,
    },
    {
        "title": "一箭12星成功发射 吉利星座一期72颗卫星完成组网",
        "source": "央视新闻",
        "date": "2026-12-27",
        "url": "https://news.cctv.com/2026/12/27/ARTI7j7l2YfxBHEEJvaWK2vJ261227.shtml",
        "category": "部委动态",
        "priority_score": 85,
        "is_summit_level": False,
        "summary": "北京时间12月27日8时51分，我国太原卫星发射中心在山东海阳附近海域使用捷龙三号运载火箭，以“一箭12星”方式成功将吉利星座07组卫星发射升空，卫星顺利进入预定轨道，这是捷龙三号第13次飞行。至此，由商业航天企业时空道宇自主建设的吉利星座一期规划72颗卫星全部部署完成，我国低轨卫星物联网星座完成一期组网，形成面向全球用户提供通信服务的能力。一期星座可实现除南北极外全球地表通信覆盖，日通信能力达4.5亿次，可支持全球2000万用户，已在智能网联汽车、海洋渔业、能源、水利等领域落地应用；按规划二期将部署264颗卫星，目前企业已与全球20个国家和地区运营商建立合作。",
        "collectedAt": NOW,
    },
    {
        "title": "全国铁路实行2027年一季度列车运行图 京沪高铁首次开行一站直达列车",
        "source": "央视新闻",
        "date": "2026-12-28",
        "url": "https://ysxw.cctv.cn/article.html?toc_style_id=feeds_default&item_id=3697254070821692217&channelId=1119",
        "category": "经贸动向",
        "priority_score": 72,
        "is_summit_level": False,
        "summary": "12月28日零时起，全国铁路实行2027年一季度列车运行图，同步实施第二批列车车次变更并启用新的动车组列车车次编码体系。调图后，京沪高铁首次开行北京南至上海虹桥间一站直达列车4列，全程最快4小时08分，列车全部采用复兴号动车组按时速350公里高标运行，平均旅行速度提升3.6%，共安排628列，其中大站快车141列、较调图前增加52列。全国铁路图定旅客列车12418列、货物列车24068列，分别增加219列和94列；河北衡水至黄骅港高铁、银川至巴彦浩特铁路同日开通运营，京津冀、长三角、粤港澳、成渝等主要经济圈城市间加开夕发朝至高铁动卧列车80列。",
        "collectedAt": NOW,
    },
    {
        "title": "深圳口岸年内出入境人员历史首次突破3亿人次",
        "source": "新华社",
        "date": "2026-12-27",
        "url": "https://www.news.cn/gangao/20261227/261435a3144747c39aa38eab6881fb30/c.html",
        "category": "经贸动向",
        "priority_score": 72,
        "is_summit_level": False,
        "summary": "深圳出入境边防检查总站12月27日发布数据，截至当日10时，年内查验出入境人员历史首次突破3亿人次，其中内地（大陆）居民1.13亿人次、港澳台居民1.78亿人次，同比分别上升20%和5.5%。今年以来经深圳口岸出入境的香港居民日均达48万人次、内地居民31万人次，单日客流年内5次创历史新高、最高达115万人次，映照粤港澳大湾区“一小时生活圈”加快形成。随着免签“朋友圈”扩大、国际航线拓展叠加APEC“中国年”效应，经深圳口岸入出境外国人达917万人次、同比增长26%，其中免签入境258万人次、同比增长53%，占入境外国人总数的56%。",
        "collectedAt": NOW,
    },
    {
        "title": "国家首个水风光一体化基地 雅砻江流域风光“双子电站”同步投产",
        "source": "央视新闻",
        "date": "2026-12-28",
        "url": "https://ysxw.cctv.cn/article.html?toc_style_id=feeds_default&item_id=5381148158786774664&channelId=1119",
        "category": "部委动态",
        "priority_score": 85,
        "is_summit_level": False,
        "summary": "12月28日，国家首个水风光一体化基地——雅砻江流域清洁能源基地牦牛山风电、扎拉山光伏两大新能源电站同步投产，此次投产装机共157万千瓦，为迎峰度冬电力保供和经济社会绿色发展提供支撑。其中牦牛山风电项目总装机60万千瓦，是川渝地区装机规模最大的风电项目，首批投产64台风机共40万千瓦；扎拉山光伏电站总装机117万千瓦，是雅砻江流域装机规模最大的新能源项目，实现全容量投产。这是该基地首次两座大型风光电站同步投产，全部投产后每年可提供清洁电能37亿千瓦时、减排二氧化碳超300万吨，基地投产总装机由此突破2450万千瓦，流域水风光一体化发展格局基本形成。",
        "collectedAt": NOW,
    },
]

hist_urls = {x.get("url", "") for dt, arr in d["archive"].items() if dt != TODAY for x in arr}
kept_urls = {x["url"] for x in kept}
ADDED = [a for a in ADDED if a["url"] not in hist_urls and a["url"] not in kept_urls]
assert len(ADDED) == 7, len(ADDED)

final = kept + ADDED
CAT_ORDER = ["元首动态", "高层动态", "重要会议", "人事任免", "部委动态", "政策发布", "经贸动向"]
final.sort(key=lambda x: (CAT_ORDER.index(x["category"]) if x["category"] in CAT_ORDER else 99,
                          -x.get("priority_score", 0)))

d["archive"][TODAY] = final
d["todayCount"] = len(final)
d["lastUpdated"] = "2026-12-28 09:32"
d["stats"]["totalArticles"] = sum(len(v) for v in d["archive"].values())
d["stats"]["latestDate"] = TODAY
d["stats"]["summitCount"] = sum(1 for x in final if x.get("is_summit_level"))

json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

errs = []
urls = [x["url"] for x in final]
if len(urls) != len(set(urls)): errs.append("重复URL")
if set(urls) & hist_urls: errs.append("跨期URL交集")
for x in final:
    for k in ("title", "source", "date", "url", "category", "summary", "priority_score"):
        if not x.get(k): errs.append(f"字段缺失:{k}:{x['title'][:20]}")
    if len(x["title"]) < 8: errs.append("短标题")
    if len(x["summary"]) < 80: errs.append(f"短摘要:{x['title'][:20]}")
    if x["collectedAt"][:10] != TODAY: errs.append("collectedAt异常")
    if x["date"] < YESTERDAY: errs.append("date<昨天")
    if any(e in x["summary"] for e in ("&nbsp;", "&amp;", "&gt;", "&mdash;", "&ldquo;")): errs.append("裸实体")
    if "zaobao.com" in x["url"] or "tv.cctv.com" in x["url"]: errs.append("禁源URL")
    if x["source"] == "中国政府网·要闻":
        cap = {"元首动态": 100, "高层动态": 95, "重要会议": 88, "人事任免": 87,
               "部委动态": 88, "政策发布": 80, "经贸动向": 85}[x["category"]]
        if x["priority_score"] < cap: errs.append(f"gov要闻boost不足:{x['title'][:20]}")

print(f"删除 {len(deleted)} 条，修改 {len(MODS)} 条，补录 {len(ADDED)} 条")
print(f"最终今日版面 {len(final)} 条")
print("分类分布:", dict(Counter(x["category"] for x in final)))
print("分数分布:", dict(sorted(Counter(x["priority_score"] for x in final).items(), reverse=True)))
print("≥85:", sum(1 for x in final if x["priority_score"] >= 85), "/", len(final))
print("最短摘要:", min(len(x["summary"]) for x in final))
print("自检:", "全绿" if not errs else errs)
assert not errs

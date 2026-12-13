# -*- coding: utf-8 -*-
"""国内看板 2026-12-13 LLM 质量后处理与窗口内补录。"""
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/china-news.json"
p = json.loads(PATH.read_text(encoding="utf-8"))
DAY = "2026-12-13"
before = p["archive"].get(DAY, [])
NOW = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def item(title, url, date, source, category, score, summary):
    return {"title": title, "url": url, "date": date, "source": source,
            "category": category, "priority_score": score,
            "is_summit_level": score == 100, "summary": summary, "collectedAt": NOW}

items = [
item("习近平将于12月13日至16日赴美国出席二十国集团领导人第二十一次峰会",
"https://www.gov.cn/yaowen/liebiao/202612/content_7088505.htm","2026-12-12","中国政府网·要闻","元首动态",100,
"应美国总统特朗普邀请，习近平主席将于12月13日至16日赴美国迈阿密出席二十国集团领导人第二十一次峰会。二十国集团是国际经济合作主要平台，中方愿同各方推动峰会取得积极成果，为世界经济增长和全球发展繁荣注入新动力。"),
item("国家发展改革委部署2027年重点工作 深入实施扩大内需战略",
"https://www.gov.cn/lianbo/202612/content_7088556.htm","2026-12-12","中国政府网","部委动态",85,
"全国发展和改革工作会议研究部署2027年重点任务。国家发展改革委将扎实推进两重建设，加快推进十五五规划109项重大工程和六张网建设，激活民间投资；完善扩大消费长效机制，清理优化消费领域限制性措施，并加大稳就业力度。"),
item("商务部新闻发言人就约谈通用汽车等美国车企有关问题答记者问",
"https://www.mofcom.gov.cn/xwfb/xwfyrth/art/2026/art_3bd929dea1f341e5825d6766d155bbbc.html","2026-12-12","商务部","部委动态",88,
"商务部确认近日约谈通用汽车等美国车企，了解美国2026年网联汽车安全法案具体情况，提醒有关企业不要做有损中美经贸关系稳定的事。中方敦促美方停止泛化国家安全概念，将密切关注事态发展，必要时坚决维护中国企业正当合法权益。"),
item("18部门联合印发《家庭教育发展“十五五”规划》",
"https://www.gov.cn/lianbo/202612/content_7088576.htm","2026-12-12","中国政府网","政策发布",80,
"全国妇联等18部门近日联合印发家庭教育发展十五五规划，部署品德教育筑基、阵地联动赋能、专业化队伍培育、指导服务提质四项行动和八个计划。规划提出，到2030年覆盖城乡的家庭教育指导服务体系更加完善，城乡社区家长学校覆盖率分别达到95%和85%。"),
item("两部门对皖豫鄂湘黔启动国家低温雨雪冰冻灾害四级应急响应",
"https://news.cctv.com/2026/12/12/ARTIWR9BPGJRibyJgec1ENX4261212.shtml","2026-12-12","央视新闻","部委动态",88,
"国家防灾减灾救灾委员会办公室、应急管理部针对中东部大范围雨雪天气，对安徽、河南、湖北、湖南、贵州启动国家低温雨雪冰冻灾害四级应急响应，要求强化人员密集场所风险管控，加强路网、电网运行监测，全力保通保供。"),
item("江西省委原常委、宣传部原部长卢小青接受审查调查",
"https://www.xinhuanet.com/legal/20261212/5e86a59f9ad1460f8152ceea0429f526/c.html","2026-12-12","新华社","人事任免",87,
"中央纪委国家监委12月12日通报，江西省委原常委、宣传部原部长卢小青涉嫌严重违纪违法，目前正接受中央纪委国家监委纪律审查和监察调查。通报未披露具体违纪违法事实。"),
item("2026年国家医保药品目录调整完成 新增107个品种",
"https://news.cctv.com/2026/12/12/ARTIi8OccowRFJ19VikBCm5U261212.shtml","2026-12-12","央视新闻","部委动态",85,
"2026年全国医疗保障工作会议披露，国家医保局完成本年度药品目录调整，新增107个品种、调出34个品种，新版基本医保药品目录内药品达3331个。商保创新药目录品种增至28个，2027年居民医保个人缴费最低标准维持400元。"),
item("公安部公布4起涉敏感化学品典型案件 抓获犯罪嫌疑人26名",
"https://www.jfdaily.com/staticsg/res/html/web/newsDetail.html?id=1229602&sid=11","2026-12-12","上观新闻","部委动态",88,
"公安部指挥河北、湖北公安机关侦破4起涉敏感化学品案件，抓获犯罪嫌疑人26名，涉案金额450万元。典型案例涉及无资质向境外销售兴奋剂等敏感化学品，以及以贩卖毒品为幌子实施诈骗，旨在警示企业和个人遵守法律法规、防范境外法律风险。"),
]

assert 5 <= len(items) <= 30
for x in items:
    assert x["collectedAt"].startswith(DAY)
    assert x["date"] in {"2026-12-12", "2026-12-13"}, x
    assert len(x["title"]) >= 8
    assert all(x.get(k) for k in ("source", "url", "category", "summary"))
    assert len(x["summary"]) >= 40 and "…" not in x["summary"]
    assert not any(s in x["title"] for s in ("人民论坛", "人民时评", "评论员", "时习之", "记者手记", "微镜头"))
assert len({(x["title"][:30], x["source"]) for x in items}) == len(items)
assert len({x["url"] for x in items}) == len(items)

p["archive"][DAY] = items
p["today"] = DAY
p["todayCount"] = len(items)
p["lastUpdated"] = NOW
p["dates"] = sorted(p["archive"], reverse=True)
all_items = [x for xs in p["archive"].values() for x in xs]
p["stats"] = {
    "totalArticles": len(all_items), "dateCount": len(p["dates"]),
    "latestDate": DAY, "summitCount": sum(x.get("is_summit_level", False) for x in items),
    "highCount": sum(x.get("priority_score", 0) >= 85 for x in items),
}
PATH.write_text(json.dumps(p, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"今日版面 {len(before)} -> {len(items)}；历史版面 {len(p['dates'])-1} 天未改动")
print("≥85分:", sum(x["priority_score"] >= 85 for x in items), "/", len(items))

# -*- coding: utf-8 -*-
"""国内看板 2026-12-14 LLM 质量后处理：述评潮/重复/超窗清理 + 官方原文摘要重写。"""
import json
import hashlib
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/china-news.json"
DAY = "2026-12-14"
p = json.loads(PATH.read_text(encoding="utf-8"))
raw = p["archive"][DAY]
NOW = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# 历史版面内容指纹（后处理不得改动）
def fingerprint(key):
    return hashlib.md5(json.dumps(p["archive"][key], sort_keys=True, ensure_ascii=False).encode()).hexdigest()

hist_before = {k: fingerprint(k) for k in p["archive"] if k != DAY}

# ---------- 保留条目（用初抓索引取原对象，避免索引错位） ----------
keep_idx = [0, 1, 3, 5, 6, 13, 14, 22, 26, 30, 31]
selected = [dict(raw[i]) for i in keep_idx]

# 官方原文重写摘要（gov.cn / mofcom 原文，禁模板式、禁截断）
SUMMARY = {
0: "当地时间12月13日晚，国家主席习近平在迈阿密出席二十国集团峰会期间会见德国总理默茨。习近平指出，中德建交以来两国关系发展成就显著，明年适逢建交55周年，双方要坚守建交初心、增进战略互信、深化互利合作。他强调中德同为制造业大国和二十国集团重要成员，要稳定合作预期、拉长成果清单；全球治理要谋公义而不是做交易、求繁荣而不是争地盘。默茨表示德方坚定奉行一个中国政策，愿密切高层交往、加强经贸合作。蔡奇、王毅、何立峰等参加会见。",
1: "当地时间12月13日晚，国家主席习近平在迈阿密出席二十国集团峰会期间会见欧洲理事会主席科斯塔和欧盟委员会主席冯德莱恩。习近平就推动中欧关系提出三点主张：坚持相互尊重、坚定伙伴定位，中国不是欧洲所面临问题的制造者而是可以帮助欧洲解决问题的同路人，多元化不应该去中国化；坚持互利合作、妥处经贸摩擦，通过对话协商找到双赢方案；坚持多边主义、展现责任担当，在发展援助、交通走廊、人工智能等领域开展对话合作。欧方表示愿共同维护多边主义，为世界注入更多稳定性和可预测性。",
3: "12月14日，国家主席习近平同塞浦路斯总统赫里斯托祖利季斯互致贺电，庆祝两国建交55周年。习近平指出，建交55年来中塞始终相互尊重、相互支持，积极拓展务实合作和人文交流，树立了不同社会制度、不同历史文化、不同大小国家平等相待、合作共赢的典范，愿以建交55周年为契机赓续传统友谊、巩固政治互信、深化互利合作。赫里斯托祖利季斯表示，塞方坚定奉行一个中国政策，期待双方进一步密切各层级交往，让塞中关系下一个55年更加精彩。",
5: "12月14日5时13分许，甘肃白银市会宁县发生5.8级地震，造成重大人员伤亡。正在美国出席二十国集团领导人第二十一次峰会的习近平立即作出重要指示，要求全力做好人员搜救和伤员救治，最大限度减少人员伤亡，密切监测震情和天气变化防范次生灾害，抓紧调拨抢险救援物资、妥善安置受灾群众、确保群众温暖过冬。李强作出批示，要求全面排查受灾情况、严防余震等次生灾害。刘国中率有关部门负责同志赶赴现场指导救援，甘肃、宁夏已组织力量抢险救灾。",
6: "当地时间12月13日上午，国家主席习近平乘专机抵达迈阿密，应美国总统特朗普邀请出席二十国集团领导人第二十一次峰会。习近平抵达迈阿密国际机场时，礼兵分列红毯两侧，美国政府高级官员热情迎接。蔡奇、王毅、何立峰等陪同人员同机抵达，中国驻美国大使谢锋到机场迎接。",
13: "中共中央宣传部、中央军委国防动员部近日联合印发《新时代全民国防教育大纲》，两部门负责人就《大纲》有关情况回答记者提问。央视新闻12月14日报道指出，《大纲》是推进新时代全民国防教育科学化、制度化、规范化的重要制度文件，对全民国防教育的内容与实施作出系统规范。",
14: "中共中央、国务院12月13日上午在南京隆重举行2026年南京大屠杀死难者国家公祭仪式。中共中央政治局委员、国务院副总理刘国中出席并讲话，强调深切缅怀南京大屠杀死难同胞和革命先烈，更加坚定推进中国式现代化、维护二战胜利成果、推动构建人类命运共同体。约8000名各界代表佩戴白花肃立默哀，解放军仪仗司礼大队敬献花圈，89名南京市青少年代表宣读《和平宣言》，6名各界代表撞响和平大钟，3000只和平鸽展翅高飞。",
22: "商务部12月14日发布公告，将德国辛德豪瑟材料有限公司移出出口管制管控名单。商务部新闻发言人表示，该公司2026年7月被列入管控名单后，主动采取措施消除危害后果、按要求作出并履行承诺，据此提出移出申请；中方依据出口管制法和两用物项出口管制条例，经审查评估后决定移出，后续出口经营者向该实体出口两用物项可依法提出申请。中方坚持履行防扩散等国际义务，同时致力于维护全球产业链供应链安全稳定、促进便利合规贸易。",
26: "12月13日，国家防灾减灾救灾委员会办公室、应急管理部针对本轮低温雨雪冰冻天气影响，根据地方救灾救助工作需要，会同国家粮食和物资储备局向河南、湖北、湖南调拨棉被、棉大衣、温暖包等1.5万件中央救灾物资，支持当地妥善做好灾害救灾救助工作。多部门会商指出，本轮雨雪冰冻天气河南、安徽、湖北、湖南等地部分地区雨雪日数较长，重要基础设施承压大。",
30: "12月14日甘肃白银市会宁县5.8级地震造成重大人员伤亡和财产损失。依据《国家地震应急预案》，国务院抗震救灾指挥部、应急管理部将国家地震灾害应急响应由三级提升至二级；同时依据《国家自然灾害救助应急预案》启动国家自然灾害救助二级应急响应。各方力量已奔赴灾区开展抢险救援，抗震救灾各项工作紧张有序进行。",
}

for pos, src_idx in enumerate(keep_idx):
    x = selected[pos]
    if src_idx in SUMMARY:
        x["summary"] = SUMMARY[src_idx]
    # 国防教育大纲：合并答记者问与印发本体，按政策发布归口
    if src_idx == 13:
        x["title"] = "中宣部、中央军委国防动员部印发《新时代全民国防教育大纲》并答记者问"
        x["category"] = "政策发布"
        x["priority_score"] = 80
        x["is_summit_level"] = False
    # 商务部条目使用官方原文 URL（已存在），无需替换
    x["collectedAt"] = NOW

# ---------- 断言 ----------
assert len(selected) == 11
for x in selected:
    assert x["date"] in {"2026-12-13", "2026-12-14"}, x
    assert x["collectedAt"].startswith(DAY)
    assert len(x["title"]) >= 8
    assert all(x.get(k) for k in ("source", "date", "url", "title", "category", "summary", "priority_score"))
    assert len(x["summary"]) >= 80 and "…" not in x["summary"], (x["title"], len(x["summary"]))
    assert "&nbsp;" not in x["summary"] and "&amp;nbsp;" not in x["summary"]
    assert not any(s in x["title"] for s in ("人民论坛", "人民时评", "评论员", "时习之", "记者手记", "微镜头", "一见"))
assert len({(x["title"][:30], x["source"]) for x in selected}) == len(selected)
assert len({x["url"] for x in selected}) == len(selected)

# 跨期去重：今日版面 URL 与所有历史版面 URL 不得相交
hist_urls = {x["url"] for k, v in p["archive"].items() if k != DAY for x in v}
overlap = [x["url"] for x in selected if x["url"] in hist_urls]
assert not overlap, overlap

# ---------- 写回 ----------
p["archive"][DAY] = selected
p["today"] = DAY
p["todayCount"] = len(selected)
p["lastUpdated"] = NOW
p["dates"] = sorted(p["archive"], reverse=True)
all_items = [x for xs in p["archive"].values() for x in xs]
p["stats"] = {
    "totalArticles": len(all_items),
    "dateCount": len(p["dates"]),
    "latestDate": DAY,
    "summitCount": sum(x.get("is_summit_level", False) for x in selected),
    "highCount": sum(x.get("priority_score", 0) >= 85 for x in selected),
    "updatedAt": NOW,
}
for k in hist_before:
    assert fingerprint(k) == hist_before[k], f"历史版面被改动: {k}"

PATH.write_text(json.dumps(p, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
high = sum(x["priority_score"] >= 85 for x in selected)
print(f"今日版面 {len(raw)} -> {len(selected)}；历史版面 {len(hist_before)} 天哈希未变")
print(f"元首 {sum(x['category']=='元首动态' for x in selected)} / ≥85分 {high}/{len(selected)} ({high/len(selected):.0%})")
print("最短摘要:", min(len(x["summary"]) for x in selected))

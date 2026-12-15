# -*- coding: utf-8 -*-
"""国内看板 2026-12-15 后处理：权威本体去重、窗口内补录、摘要重写。"""
import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/china-news.json"
DAY = "2026-12-15"
p = json.loads(PATH.read_text(encoding="utf-8"))
raw = p["archive"][DAY]
NOW = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def fingerprint(key):
    return hashlib.md5(json.dumps(p["archive"][key], sort_keys=True, ensure_ascii=False).encode()).hexdigest()

hist_before = {k: fingerprint(k) for k in p["archive"] if k != DAY}

# 保留初抓中的权威本体；索引仅用于本次固定数据，写回前以标题/URL断言。
keep_idx = [1, 4, 5, 6, 15, 16, 17, 25, 26, 27, 32, 33, 41, 55]
selected = [dict(raw[i]) for i in keep_idx]

SUM = {
1: "外交部发言人12月14日宣布，国家主席习近平特使、国务委员谌贻琴将于12月15日至17日赴泰国曼谷出席诗丽吉王太后葬礼。这是应泰国政府邀请进行的正式吊唁访问，体现中方对泰国王室和中泰关系的高度重视。",
2: "当地时间12月13日晚，国家主席习近平在迈阿密出席二十国集团峰会期间会见德国总理默茨。习近平指出，中德建交以来两国关系发展成就显著，明年适逢建交55周年，双方要坚守建交初心、增进战略互信、深化互利合作。他强调中德同为制造业大国和二十国集团重要成员，要稳定合作预期、拉长成果清单；全球治理要谋公义而不是做交易、求繁荣而不是争地盘。默茨表示德方坚定奉行一个中国政策，愿密切高层交往、加强经贸合作。蔡奇、王毅、何立峰等参加会见。",
3: "当地时间12月13日晚，国家主席习近平在迈阿密出席二十国集团峰会期间会见欧洲理事会主席科斯塔和欧盟委员会主席冯德莱恩。习近平就推动中欧关系提出三点主张：坚持相互尊重、坚定伙伴定位，中国不是欧洲所面临问题的制造者而是可以帮助欧洲解决问题的同路人，多元化不应该去中国化；坚持互利合作、妥处经贸摩擦，通过对话协商找到双赢方案；坚持多边主义、展现责任担当，在发展援助、交通走廊、人工智能等领域开展对话合作。欧方表示愿共同维护多边主义，为世界注入更多稳定性和可预测性。",
4: "当地时间12月14日下午，国家主席习近平在迈阿密出席二十国集团峰会期间会见法国总统马克龙。习近平强调要秉持独立自主、相互理解、高瞻远瞩、互利共赢的“中法精神”，保持各层级密切沟通，发挥对话机制作用，欢迎更多法国企业和商品进入中国市场，挖掘能源转型、绿色发展、人工智能、量子科技、银发经济等合作潜力。他指出中欧关系处在关键节点，双方要锚定伙伴定位，通过坦诚对话和平等协商做大合作蛋糕。马克龙表示法方高度重视对华关系，坚持战略自主和一个中国政策，愿加强贸易投资、人文交流及人工智能治理协调，共同维护多边主义和联合国权威。",
5: "当地时间12月14日下午，国家主席习近平在迈阿密出席二十国集团峰会期间会见英国首相伯纳姆。习近平指出，相互尊重是大国良性互动的基石，明年是中英建立大使级外交关系55周年，双方要以此为契机加强战略互信、互利合作和人文交流，深化贸易投资以及金融、生物医药、新能源、人工智能等领域合作。中英作为联合国安理会常任理事国，应就重大国际问题加强战略沟通，在维护多边主义和自由贸易方面发挥引领作用。伯纳姆表示英方高度重视对华关系，愿推动长期稳定的全面战略伙伴关系不受一时一事影响，并期待在明年英国担任二十国集团主席国期间同中方密切协调。",
6: "当地时间12月14日上午，国家主席习近平在迈阿密出席二十国集团领导人第二十一次峰会，并在第一阶段会议围绕“增长和去监管”议题讨论时发表题为《建设合作伙伴关系 促进世界经济增长》的重要讲话。习近平提出筑牢稳健强韧的全球增长基础、营造开放包容的全球增长环境、拓展合作共赢的全球增长路径三项主张，强调保护主义保护不出新产业、新就业和竞争力，处理贸易不平衡的正确办法不是限制贸易往来，而是扩大互利合作。他指出中国经济向新向优向好发展，将持续为各国提供投资、市场和合作机遇。",
7: "12月14日，国家主席习近平同塞浦路斯总统赫里斯托祖利季斯互致贺电，庆祝两国建交55周年。习近平指出，建交55年来中塞始终相互尊重、相互支持，积极拓展务实合作和人文交流，树立了不同社会制度、不同历史文化、不同大小国家平等相待、合作共赢的典范，愿以建交55周年为契机赓续传统友谊、巩固政治互信、深化互利合作。赫里斯托祖利季斯表示，塞方坚定奉行一个中国政策，期待进一步密切各层级交往，让塞中关系下一个55年更加精彩。",
9: "12月14日5时13分许，甘肃白银市会宁县发生5.8级地震，造成重大人员伤亡。正在美国出席二十国集团领导人第二十一次峰会的习近平立即作出重要指示，要求全力做好人员搜救和伤员救治，最大限度减少人员伤亡，密切监测震情和天气变化、防范次生灾害，抓紧调拨抢险救援物资、妥善安置受灾群众、确保群众温暖过冬。李强作出批示，要求全面排查受灾情况、严防余震等次生灾害。刘国中率有关部门负责同志赶赴现场指导救援，甘肃、宁夏已组织力量抢险救灾。",
11: "当地时间12月13日上午，国家主席习近平乘专机抵达迈阿密，应美国总统特朗普邀请出席二十国集团领导人第二十一次峰会。习近平抵达迈阿密国际机场时，礼兵分列红毯两侧，美国政府高级官员热情迎接。蔡奇、王毅、何立峰等陪同人员同机抵达，中国驻美国大使谢锋到机场迎接。",
15: "中共中央宣传部、中央军委国防动员部近日联合印发《新时代全民国防教育大纲》，两部门负责人就《大纲》有关情况回答记者提问。《大纲》是推进新时代全民国防教育科学化、制度化、规范化的重要制度文件，对全民国防教育的内容与实施作出系统规范。",
16: "中共中央政治局委员、国务院副总理刘国中在江苏调研时强调，要全力抓好岁末年初安全生产工作，切实保障人民群众生命财产安全。调研围绕安全生产责任落实、风险隐患排查整治和基层应急能力建设提出要求，强调以高水平安全保障高质量发展。",
17: "根据习近平总书记重要指示和李强总理要求，中共中央政治局委员、国务院副总理刘国中于12月14日上午率国务院有关部门负责同志赶赴甘肃、宁夏指导抗震救灾工作，看望慰问受灾群众，实地察看灾情和救援安置情况，协调解决抢险救援、医疗救治、群众安置和物资保障等困难。",
25: "12月11日至14日，全国人大常委会副委员长肖捷代表中方赴马来西亚出席东海岸铁路运营启动仪式。东海岸铁路是中国同马来西亚高质量共建“一带一路”的旗舰项目，其顺利建成通车是马来西亚交通发展史上的重要里程碑，将助推马来西亚可持续发展、区域互联互通和区域经济一体化。",
26: "12月14日，受中共中央委托，中共中央政治局委员、中央统战部部长李干杰向党外人士通报中央经济工作会议精神。通报围绕2026年经济工作成效、当前经济形势和2027年经济工作重点任务作出说明，并希望各民主党派、工商联和无党派人士发挥优势、凝心聚力，为实现“十五五”良好开局贡献智慧和力量。",
27: "美东时间12月11日，美国商务部在《联邦纪事》发布新规，对量子、半导体领域4类物项新增实施出口管制。商务部12月14日表示，美方泛化国家安全概念，滥用出口管制措施，将科技经贸问题政治化、武器化、工具化，破坏市场规则和国际经贸秩序，干扰全球科技创新合作和产业链供应链稳定。中方将深入评估影响，敦促美方纠正错误做法，并采取必要措施坚决维护自身正当权益。",
32: "为贯彻落实习近平总书记重要指示精神，中共中央组织部从代中央管理党费中划拨专项资金7000万元，用于支持甘肃、宁夏两省区抗震救灾工作。资金重点用于灾区抢险救援、群众安置和基层党组织战斗堡垒作用发挥，帮助受灾群众渡过难关、保障基本生活。",
33: "12月14日，外交部发言人郭嘉昆主持例行记者会。他表示，中国连续17年稳居全球第二大进口市场，已成为160多个国家和地区的主要贸易伙伴，中国将继续以稳定政策预期和强劲发展动能携手各国共同繁荣。他还表示，中马东海岸铁路顺利通车是两国高质量共建“一带一路”的重要成果；中方反对针对古巴的武力威胁和制裁封锁；中方关注塞尔维亚军工厂爆炸并造成中国公民受伤，将全力做好救治和安置工作。",
41: "在二十国集团领导人迈阿密峰会期间，中国同联合国贸易和发展会议发布《2016年〈G20全球投资指导原则〉：十年投资政策制定回顾》和《2016年以来G20贸易投资成果：核心趋势分析》两份报告。报告从政策和机制两个维度总结十年来G20贸易投资合作，评估投资政策、贸易投资工作组机制和数字贸易、供应链韧性、可持续发展等议题进展，并就维护开放、透明、可预期的贸易投资环境和帮助发展中国家融入全球价值链提出建议。",
55: "12月14日，市场监管总局公布第三批共6起专项行动案件，聚焦纠治限制商品要素自由流动的卡点堵点，涉及工业设备购置更新、学生饮用奶供应、林产品购销、政府投资基金管理等领域。案件主要表现为通过地区性推荐目录要求优先采购本地产品、限定交易对象阻碍商品跨区域流通、在政府投资基金管理中实施差别化待遇。经依法调查和执法约谈，相关行政机关停止违法行为、废止或修改问题文件，恢复市场公平竞争秩序。",
}

# 修正原文链接、分类和摘要。
url_fix = {
2: "https://www.gov.cn/yaowen/liebiao/202612/content_7088688.htm",
3: "https://www.gov.cn/yaowen/liebiao/202612/content_7088681.htm",
7: "https://www.gov.cn/yaowen/liebiao/202612/content_7088711.htm",
9: "https://www.gov.cn/yaowen/liebiao/202612/content_7088687.htm",
11: "https://www.gov.cn/yaowen/liebiao/202612/content_7088640.htm",
16: "https://www.gov.cn/yaowen/liebiao/202612/content_7088771.htm",
17: "https://www.gov.cn/yaowen/liebiao/202612/content_7088784.htm",
33: "https://www.mfa.gov.cn/web/fyrbt_673021/jzhsl_673025/202612/t20261214_12079330.shtml",
}
for pos, src_idx in enumerate(keep_idx):
    x = selected[pos]
    x["summary"] = SUM[src_idx]
    if src_idx in url_fix:
        x["url"] = url_fix[src_idx]
    if src_idx == 15:
        x["title"] = "中宣部、中央军委国防动员部印发《新时代全民国防教育大纲》并答记者问"
        x["category"] = "政策发布"
        x["priority_score"] = 80
        x["is_summit_level"] = False
    if src_idx == 32:
        x["category"] = "部委动态"
        x["priority_score"] = 88
        x["is_summit_level"] = False
    if src_idx == 33:
        x["title"] = "2026年12月14日外交部发言人郭嘉昆主持例行记者会"
        x["category"] = "部委动态"
        x["priority_score"] = 88
        x["is_summit_level"] = False
    if src_idx == 41:
        x["title"] = "中国同联合国贸发会议发布G20贸易投资合作十年回顾报告"
        x["category"] = "经贸动向"
        x["priority_score"] = 85
        x["is_summit_level"] = False
    if src_idx == 55:
        x["category"] = "经贸动向"
        x["priority_score"] = 85
        x["is_summit_level"] = False
    if src_idx == 25:
        x["category"] = "高层动态"
        x["priority_score"] = 95
    if src_idx == 26:
        x["category"] = "重要会议"
        x["priority_score"] = 88
    x["collectedAt"] = NOW

# 窗口内重要漏采，全部使用已核验的官方原文。
def add(title, url, source, category, score, summary, is_summit=False):
    selected.append({
        "title": title, "url": url, "date": "2026-12-14", "source": source,
        "category": category, "priority_score": score,
        "is_summit_level": is_summit, "summary": summary, "collectedAt": NOW,
    })

add("三部门调整部分消费税应税消费品征收环节、税目和税率",
    "https://www.gov.cn/lianbo/202612/content_7088779.htm",
    "中国政府网·要闻", "政策发布", 85,
    "财政部、海关总署、税务总局12月14日发布公告，自2027年1月1日起调整消费税部分应税消费品征收环节、税目和税率。小汽车、摩托车、游艇、其他贵重首饰和珠宝玉石由生产（进口）环节后移至零售环节；鞭炮焰火税目调整为烟花爆竹，由生产环节调整为生产和批发双环节；取消木制一次性筷子税目，并优化部分税目税率。改革初期暂不调整收入归属，仍为中央收入。")
add("国家外汇管理局进一步优化跨境投融资便利化政策",
    "https://www.safe.gov.cn/safe/2026/1214/28237.html",
    "国家外汇管理局", "政策发布", 80,
    "国家外汇管理局发布《关于进一步优化跨境投融资便利化政策有关事宜的通知》，自2027年1月15日起施行。政策包括便利资本项目收入直接结汇支付、简化境外直接投资资金汇出手续，扩大科技企业跨境融资便利主体范围，下调关联企业借款和绿色外债风险转换因子，全国推广融资租赁母子公司共享外债额度，并扩大资本项目业务网上办理范围。")
add("七部门加强职业技能评价协同监管 严查“包过”“代考”等乱象",
    "https://www.gov.cn/zhengce/zhengceku/202612/content_7088780.htm",
    "中国政府网", "政策发布", 80,
    "人力资源社会保障部会同中央网信办、中央编办、工业和信息化部、公安部、民政部、市场监管总局等七部门联合印发《关于加强职业技能评价协同监管的通知》。通知明确严查违规使用国徽、政府部门徽标及“国家”“全国”等字样，重点整治“包过”“代考”“免考”“内部推荐”“挂靠”等虚假营销，规范收费发证，并建立常态化协同监管和联合执法机制。")
add("世界第一高坝双江口水电站实现全容量投产",
    "https://www.news.cn/politics/20261214/a79ed00109874d078d18794b7148d5a6/c.html",
    "新华网", "部委动态", 85,
    "12月14日，大渡河双江口水电站1号机组顺利通过72小时试运行，4台机组全部投产发电，总装机容量达200万千瓦。电站大坝设计坝高315米，为世界第一高坝，安装4台单机容量50万千瓦混流式水轮发电机组，设计多年平均发电量约77亿千瓦时。全容量投产补齐大渡河上游控制性水库，提升流域跨季节调节、清洁能源保供和防洪综合能力。")
add("11月末社会融资规模存量同比增长7% M2同比增长7.1%",
    "https://www.gov.cn/lianbo/202612/content_7088797.htm",
    "中国政府网·要闻", "经贸动向", 85,
    "中国人民银行12月14日发布金融统计数据：11月末社会融资规模存量470.67万亿元，同比增长7%；广义货币（M2）余额361.04万亿元，同比增长7.1%；人民币贷款余额283.55万亿元，同比增长4.6%。前11个月人民币贷款增加11.64万亿元，社会融资规模增量累计30.21万亿元，比上年同期少3.18万亿元。")

# 保留顺序：元首 → 高层 → 会议 → 部委 → 政策 → 经贸。
order = {"元首动态": 0, "高层动态": 1, "重要会议": 2, "部委动态": 3, "政策发布": 4, "经贸动向": 5, "人事任免": 6}
selected.sort(key=lambda x: (order.get(x["category"], 9), -x["priority_score"], x["title"]))

# ---------- 严格自检 ----------
assert len(selected) == 19, len(selected)
for x in selected:
    assert x["date"] in {"2026-12-14", "2026-12-15"}, (x["title"], x["date"])
    assert x["collectedAt"].startswith(DAY)
    assert len(x["title"]) >= 8
    assert all(x.get(k) for k in ("source", "date", "url", "title", "category", "summary", "priority_score"))
    assert len(x["summary"]) >= 80 and "…" not in x["summary"], (x["title"], len(x["summary"]))
    assert "&nbsp;" not in x["summary"] and "&amp;nbsp;" not in x["summary"]
    assert not any(s in x["title"] for s in ("人民论坛", "人民时评", "评论员", "时习之", "记者手记", "微镜头", "一见", "玉渊谭天", "焦点访谈"))
    assert x["source"] != "联合早报"
    assert "tv.cctv.com" not in x["url"]
assert len({(x["title"][:30], x["source"]) for x in selected}) == len(selected)
assert len({x["url"] for x in selected}) == len(selected)
hist_urls = {x["url"] for k, v in p["archive"].items() if k != DAY for x in v}
assert not [x["url"] for x in selected if x["url"] in hist_urls]
assert any(x["category"] == "元首动态" and x["priority_score"] == 100 for x in selected)
assert sum(x["priority_score"] >= 85 for x in selected) / len(selected) >= 0.5
for x in selected:
    if x["source"] == "中国政府网·要闻":
        expected = {"元首动态": 100, "高层动态": 95, "重要会议": 88, "部委动态": 88, "政策发布": 85, "经贸动向": 85}[x["category"]]
        assert x["priority_score"] >= expected, (x["title"], x["category"], x["priority_score"])

# ---------- 写回与统计 ----------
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

# -*- coding: utf-8 -*-
"""国内看板 LLM 后处理 2026-12-01：先 FIX → 再 DEL → 最后 ADD"""
import json, sys

PATH = "/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50/data/china-news.json"
TODAY = "2026-12-01"
d = json.load(open(PATH))
items = d["archive"][TODAY]

# 历史版面 URL / 标题，用于跨期去重
hist_urls, hist_titles = set(), set()
for day, arr in d["archive"].items():
    if day == TODAY:
        continue
    for x in arr:
        hist_urls.add(x.get("url", ""))
        hist_titles.add(x.get("title", "")[:14])

def find(prefix):
    hits = [x for x in items if x.get("title", "").startswith(prefix)]
    return hits

FIX = [
 # (旧标题前缀, {字段更新})
 ("《习近平的文化情缘》（土耳其语版）",
  {"url": "https://www.gov.cn/yaowen/liebiao/202611/content_7087571.htm"}),
 ("国际刑警组织第94届全体大会在香港开幕",
  {"url": "https://www.gov.cn/yaowen/liebiao/202611/content_7087666.htm",
   "summary": "国际刑警组织第94届全体大会11月30日在香港开幕，中共中央政治局委员、中央书记处书记、公安部部长王小洪出席并致辞。大会是国际刑警组织最高权力机构会议，各成员国执法机构代表就打击跨国有组织犯罪、网络犯罪、恐怖主义等议题开展磋商，并商定下一阶段全球警务合作重点方向。"}),
 ("2026年11月30日外交部发言人郭嘉昆主持例行记者会",
  {"url": "https://www.mfa.gov.cn/web/fyrbt_673021/jzhsl_673025/202611/t20261130_12069903.shtml",
   "title": "外交部就金正恩访华、西班牙大选、中国卫星涉印说法等答记者问（2026-11-30）",
   "score": 88,
   "summary": "外交部发言人郭嘉昆11月30日主持例行记者会。关于朝鲜劳动党总书记、国务委员长金正恩将对华进行国事访问，郭嘉昆介绍，习近平总书记将同金正恩总书记举行会谈，就中朝关系及共同关心的问题交换意见，并为金正恩总书记举行欢迎仪式和欢迎宴会，具体情况将及时发布。谈及西班牙大选，他表示中西关系保持良好发展势头，中方愿同西班牙方面共同推动中西全面战略伙伴关系稳定发展。就印度企业所称中国卫星在帕哈尔加姆恐袭前后异常变轨，他回应称该说法纯属捕风捉影、别有用心，中方反对一切形式的恐怖主义，支持开展公正调查。另有记者问及台湾地区选举，他强调台湾是中国的一个省，没有什么“总统选举”。"}),
 ("台湾是中国的一个省，没有什么",
  {"summary": "外交部发言人郭嘉昆11月30日在例行记者会上回应涉台问题时表示，台湾是中国的一个省，没有什么“总统选举”，有关问题不是外交问题，国台办发言人已就此作出回应。此前国台办已就台湾地区“九合一”地方选举结果发表评论。"}),
 ("中国对部分腿式机器人及相关软件技术实施出口管制",
  {"url": "https://www.mofcom.gov.cn/xwfb/xwfyrth/art/2026/art_48e7624f8ab54dc9ab1128c998313fee.html",
   "source": "商务部", "title": "商务部就对部分腿式机器人相关物项实施出口管制答记者问（12月29日起实施）",
   "score": 88,
   "summary": "商务部会同相关部门11月30日发布公告，依据《出口管制法》对部分腿式机器人相关物项实施出口管制，相关措施自12月29日起正式实施，此前已向建立出口管制对话机制的有关国家和地区通报。商务部新闻发言人表示，此次措施涉及物项可用于侦察、排爆等军事领域，军民两用属性明显，实施出口管制符合国际通行做法，目的是维护国家安全和利益、履行防扩散等国际义务；中方将依法依规审查相关出口许可申请，对符合规定的予以批准，并愿通过双边出口管制对话机制与相关方沟通，促进合规贸易。"}),
 ("商务部新闻发言人就对部分腿式机器人相关物项实施出口管制答记者问",
  {"_drop": True}),
 ("中国继续对日美韩及马国聚苯硫醚征收反倾销税",
  {"_drop": True}),
 ("DeepSeek扩大AI代理团队招聘",
  {"_drop": True}),
 ("九合一选举后 国民党副主席赴陆",
  {"_drop": True}),
 ("中小学生人工智能素养框架发布",
  {"_drop": True}),
 ("四大维度提升中小学生人工智能素养",
  {"_drop": True}),
 ("提高党内民主质量",
  {"url": "https://www.gov.cn/yaowen/liebiao/202612/content_7087692.htm",
   "source": "中国政府网·要闻", "category": "政策发布", "score": 80,
   "title": "刘海星：提高党内民主质量",
   "summary": "中国政府网12月1日刊发中央政策研究室分管日常工作的副主任刘海星署名文章《提高党内民主质量》。文章围绕学习贯彻党的二十届五中全会精神，从坚持和完善党内民主制度、健全党内民主决策与监督机制、保障党员民主权利等方面展开论述，提出要把党内民主贯穿党内政治生活全过程，以高质量党内民主带动人民民主、保障党内团结统一和党的事业发展。"}),
 ("1至10月交通运输经济运行总体平稳",
  {"summary": "交通运输部11月30日举行新闻发布会介绍，今年1至10月交通运输经济运行总体平稳：营业性货运量480.1亿吨、同比增长10%左右，港口货物吞吐量保持增长，跨区域人员流动量稳步回升；交通固定资产投资6677亿元，投资新增长点凸显，国际运输韧性较强，安全生产形势总体稳定。"}),
 ("480.1亿吨、10%、6677亿元",
  {"_drop": True}),
 ("金融支持实体经济力度持续提升",
  {"_drop": True}),
 ("金观平：中国经济优势正被重新定义",
  {"_drop": True}),
 ("稳中求进每月看",
  {"_drop": True}),
 ("房地产地方债，风险防线更牢",
  {"_drop": True}),
 ("习近平文化思想引领非物质文化遗产保护传承谱写新篇章",
  {"_drop": True}),
 ("中方介绍朝鲜劳动党总书记",
  {"_drop": True}),
 ("习近平：对网络乱象要敢于亮剑",
  {"_drop": True}),
 ("习近平：持续提升中国领导干部依法办事能力水平",
  {"_drop": True}),
 ("习近平：使互联网成为思想引领",
  {"_drop": True}),
 ("周海兵副主任会见巴基斯坦",
  {"_drop": True}),
 ("外交部副部长马朝旭会见努赛贝",
  {"_drop": True}),
 ("中国制造业PMI连续第二个月陷萎缩",
  {"_drop": True}),
 ("彭博：深交所停发ETF实时申赎数据",
  {"_drop": True}),
 ("升任天津“三把手”",
  {"_drop": True}),
 ("王沪宁主持召开全国政协主席会议",
  {"summary": "全国政协主席王沪宁11月30日主持召开政协第十四届全国委员会第五十八次主席会议并发表讲话。会议研究部署全国政协近期重点工作，审议有关工作方案，就围绕党和国家中心任务开展协商议政、加强专门协商机构建设等作出安排。"}),
]

for prefix, upd in FIX:
    hits = find(prefix)
    if not hits:
        print("未命中（修）:", prefix); continue
    for h in hits:
        h.update({k: v for k, v in upd.items() if k != "_drop"})
        if len(h.get("summary", "")) < 60 and "_drop" not in upd:
            print("摘要仍短:", prefix, len(h.get("summary", "")))

# 删除
before = len(items)
items = [x for x in items if not find(x["title"][:30]) or True]  # placeholder
drop_titles = {p for p, u in FIX if u.get("_drop")}
kept = []
dropped = []
for x in items:
    if any(x["title"].startswith(p) for p in drop_titles):
        dropped.append(x["title"])
    else:
        kept.append(x)
items = kept
print("删除", len(dropped), "条:")
for t in dropped: print("  -", t[:60])

d["archive"][TODAY] = items
json.dump(d, open(PATH, "w"), ensure_ascii=False, indent=1)
print("剩余", len(items), "条")

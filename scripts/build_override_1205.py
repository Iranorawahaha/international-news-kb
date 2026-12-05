#!/usr/bin/env python3
"""2026-12-05 日报 override 生成（URL 片段唯一命中 + assert + json.load 回读）"""
import json, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = '2026-12-05'
intl = json.load(open(os.path.join(BASE, 'data/news-data.json')))['archive'][TODAY]
dom = json.load(open(os.path.join(BASE, 'data/china-news.json')))['archive'][TODAY]

def pick(pool, frag, label=''):
    hits = [a for a in pool if frag in (a.get('url') or '')]
    assert len(hits) == 1, f'{label} {frag} -> {len(hits)} hits'
    return hits[0]

def U(pool, frag, label=''):
    return pick(pool, frag, label)['url']

# ---------- 国际 ----------
U_SAT   = U(intl, 'china-fired-satellite-weapon-missile', 'SATELLITE')
U_IPO   = U(intl, 'chinese-ai-firms-halt-ipo-plans', 'AI-IPO')
U_ARTEX = U(intl, 'ai-china-computer-security', 'ARTEX')
U_TSMC  = U(intl, 'trump-touts-us-lead-ai-race-china-tsmc', 'TSMC')
U_TESLA = U(intl, 'tesla-rolls-out-assisted-driving-upgrade', 'TESLA')
U_NYTAI = U(intl, 'ai-us-china-arms-race-existential', 'NYT-AI')
U_NLPM  = U(intl, 'exceptionally-unwise-dutch-pm-jetten', 'DUTCH')
U_BUDGET= U(intl, 'trump-pushes-approval-us15-trillion', 'BUDGET')
U_ANTH  = U(intl, 'a44619d4', 'ANTHROPIC')
U_EUMIN = U(intl, 'eu-exports-critical-minerals-scrap-metal', 'EU-MINERAL')

# S1 闭门证词全文
U_S1 = [U(intl,'key-takeaways-from-jensen-huang','S1-BBG1'),
        U(intl,'1e34bcd0','S1-FT'),
        U(intl,'nvidia-s-huang-asserted-lack','S1-BBG2'),
        U(intl,'willful-blindness','S1-AJ')]
# S2 特朗普再挺
U_S2 = [U(intl,'trump-says-told-republicans','S2-RTR'),
        U(intl,'cm4gn0k3yl1do','S2-BBC'),
        U(intl,'nvidia-s-brutal-week','S2-BBG')]
# S3 在华获同情
U_S3 = [U(intl,'under-fire-washington-nvidias-huang','S3-RTR'),
        U(intl,'sympathy-china-huang-congress','S3-NYT')]
# S4 财报内控
U_S4 = [U(intl,'nvidia-flags-taiwan','S4-BBG'),
        U(intl,'5b6c122b','S4-FT1'),
        U(intl,'a29e107f','S4-FT2')]

S1 = {
  "title": "综合：美众院公布黄仁勋 253 页闭门证词，承认芯片走私存在、「不记得」达 138 次",
  "title_en": "House Panel Releases 253-Page Transcript of Jensen Huang's Closed-Door Testimony",
  "category": "中美博弈",
  "source": "综合",
  "priority_score": 1000,
  "urls": U_S1,
  "items": [
    {"media": "彭博社 · 全文要点", "title": "承认「我不否认存在走私」，并有与超微相关的芯片转移证据"},
    {"media": "金融时报 · 五大要点", "title": "承认例行删除讯息、每年与特朗普通话数次、卢特尼克为主要联系人"},
    {"media": "彭博社 · Megaspeed 与私事", "title": "涉新加坡云服务商及个人关系均以「记不清」作答"},
    {"media": "半岛电视台 · 蓄意无视", "title": "两委员会主席据此要求国会在年底前完成出口管制立法"}
  ],
  "summary": "美国众议院外交事务委员会与美中战略竞争特别委员会12月4日公布黄仁勋12月1日闭门宣誓作证的253页笔录，这是国会首次完整公开其证词。据委员会统计，黄仁勋全程答「我不记得」（I do not recall）138次、答「我不知道」（I don't know）122次，笔录中提及黄乐（Alice Huang）113次。就芯片流向，他承认走私与转运确实存在——「我不否认存在走私」，并承认存在与服务器厂商超微（Super Micro）案相关的芯片转移证据，但坚称英伟达自身遵守出口管制法；就信息留存，他称有定期删除讯息的习惯并已对部分联系人设置自动删除，被问及是否删除与特朗普或商务部长卢特尼克的往来记录时称记不清；就白宫渠道，他称每年与特朗普通话「数次」，把卢特尼克列为政府内「两位主要联系人」之一；就与黄乐的关系，他称始于2024年下半年、共三到四次接触，「是我主动的」，并称2026年年中总法律顾问建议其断绝联系。他并表示从未收到美方针对黄乐的反间谍简报，国务卿鲁比奥5月访华途中也未向其提出安全关切。争议点还在于他称向中国出售先进Blackwell芯片对美国有利。委员会主席马斯特与穆勒纳尔据此指其对国家安全风险表现出「蓄意无视」，敦促国会在年底前通过更严出口管制立法；众议院情报委员会定于12月10日再次传其作证。"
}

S2 = {
  "title": "综合：特朗普再为黄仁勋辩护「没看到任何犯罪行为」，白宫与国会现公开分歧",
  "title_en": "Trump Defends Huang Again, Saying He Sees No Criminal Behavior",
  "category": "中美博弈",
  "source": "综合",
  "priority_score": 1000,
  "urls": U_S2,
  "items": [
    {"media": "路透社 · 总统表态", "title": "称「没有看到任何会让他必须离开那家公司的东西」，但已告知共和党议员该问就问"},
    {"media": "BBC · 次日辩护", "title": "称黄仁勋是美国「杰出人才」，不愿想象没有他的英伟达"},
    {"media": "彭博社 · 一周复盘", "title": "共和党议员出现与白宫分道扬镳迹象，危机从个人丑闻转向公司治理"}
  ],
  "summary": "美国总统特朗普12月4日在前往亚利桑那前对记者表示，他个人不希望英伟达失去黄仁勋，但同时称已告诉前一天在听证会上拷问黄仁勋的共和党议员「你们该问什么就问什么」。他说「我没有看到任何会让他必须离开那家公司的东西」，称英伟达是世界上最强大、最重要的公司之一，若失去黄仁勋「可能就完了」，「我们必须保护我们的杰出人才，因为我们没有太多这样的人」，但黄仁勋必须经历这些质询。次日他再次表态，称在观看12月3日参议院银行委员会听证后「当然没看到任何犯罪行为」，并称黄仁勋为美国「杰出人才」之一。这一立场与其此前「彻查到底」的公开表态形成微妙平衡：既维护黄仁勋留任，又不阻拦国会追责。彭博社复盘指出，黄仁勋一周内先后在众议院两个委员会闭门作证近12小时、在参议院银行委员会公开作证，同期公司披露财报内控「重大缺陷」、推迟季报申报、股价大跌并遭投资者集体诉讼；特朗普虽公开力挺，但共和党议员已出现与白宫分道扬镳的迹象，参议院方面要求公司保留与中国企业、中介机构及服务器运营商交易的全部记录。分析认为，危机已从个人丑闻演变为对英伟达出口合规体系与公司治理的全面审查。"
}

S3 = {
  "title": "综合：黄仁勋在华盛顿遭围攻，在中国收获同情与争议",
  "title_en": "Under Fire in Washington, Huang Finds Sympathy and Unease in China",
  "category": "中美博弈",
  "source": "综合",
  "priority_score": 1000,
  "urls": U_S3,
  "items": [
    {"media": "路透社 · 北京视角", "title": "中国科技界视其为因愿与中国做生意而受罚的美国科技巨头"},
    {"media": "纽约时报 · 舆论两面", "title": "同情与愤慨并存，其涉华安全表述引发争议"}
  ],
  "summary": "黄仁勋在华盛顿国会遭严厉质询，反而在中国赢得大量同情。路透社12月4日自北京报道，不少中国科技观察者视他为因愿意与中国做生意而受罚的美国科技巨头，多名分析师认为鉴于其中国渊源，质询带有政治动机；但他们同时指出，即便黄仁勋在华声誉完好，华盛顿不断加码的压力也使他难以把这份善意变现。北京智库全球化智库副秘书长王子辰称，黄仁勋引发共鸣是因为他是「主张与中国保持一定开放与商业往来」的美国CEO，「而就连这种有限往来也已在华盛顿遭到越来越强的政治攻击」；上海百观科技CEO吴伯凡称中国人视他为「成功的象征」以及「美中竞争中的缓冲力量」。其证词本周登上微博热搜，同情评论众多。中国外交部发言人郭嘉昆12月4日表示，中方反对把贸易、安全和科技问题「政治化」。《纽约时报》12月5日则指出舆论并非一边倒：愤慨者则认为其证词中的涉华安全表述伤害了中国民众情感。报道称这名台湾出生的美国CEO长期在中国享有远超其他美国高管的声望——春节探望员工、街头与粉丝互动、穿中式服装出席展会——如今个人私生活与政治立场同时被摆上台面。分析人士认为，这一事件让北京更清楚地看到华盛顿的权力运作方式：特朗普仍是美国最具影响力的政治人物，也是中美关系走向中最重要的变量。"
}

S4 = {
  "title": "综合：英伟达首将台湾货流纳入合规核查，财报内控曝「重大缺陷」并推迟季报",
  "title_en": "Nvidia Extends Compliance Review to Taiwan Shipments, Flags Material Weaknesses",
  "category": "AI·科技",
  "source": "综合",
  "priority_score": 1000,
  "urls": U_S4,
  "items": [
    {"media": "彭博社 · 台湾货流首入核查", "title": "在美国监管审查中首次把合规核查范围扩至台湾产品出货"},
    {"media": "金融时报 · 内控重大缺陷", "title": "股价一度大跌约 8%，拖累华尔街科技股与 AI 板块整体下行"},
    {"media": "金融时报 · 季报推迟", "title": "时点与国会作证风波重合，信息披露完整性受质疑"}
  ],
  "summary": "英伟达12月5日表示，正在重新评估部分在台湾的产品出货是否符合美国法律——这是该公司在美国监管审查中首次把合规核查范围从对华货流扩至台湾货流。同期公司宣布推迟向美国证交会提交季报，并披露在财务报告内部控制上发现「重大缺陷」（material weaknesses），管理层治理问题进一步暴露。市场反应迅速：英伟达股价12月4日大跌8.2%，拖累华尔街科技股与AI板块整体下行，公司已聘请Milbank律所律师Katyal应对投资者集体诉讼。《金融时报》指出，内控缺陷与季报延迟叠加，引发市场对这家AI芯片龙头治理能力与信息披露完整性的双重担忧，且延迟时点与CEO黄仁勋的国会作证风波高度重合。此前黄仁勋已因与美方认定的中国情报关联人黄乐的婚外情、以及英伟达芯片经走私流入中国的指控，在参众两院接连作证。市场关注点正从听证会本身转向公司治理与季报延迟是否影响其在中国及亚洲供应链的合规路径与出货节奏；分析认为，若季报继续延后，将同时冲击投资者信心与公司在出口合规审查中的谈判位置。"
}

intl_custom = [S1, S2, S3, S4]
intl_exclude_urls = U_S1 + U_S2 + U_S3 + U_S4
intl_include = [U_EUMIN]
intl_order = [U_SAT]

# ---------- 国内 ----------
D = {}
D['oy'] = U(dom, 'content_7088008.htm', 'D-欧亚集团')
D['ding'] = U(dom, 'content_7088025.htm', 'D-丁薛祥')
D['fr'] = U(dom, 'content_7088029.htm', 'D-何立峰法国')
D['cams'] = U(dom, 'content_7088006.htm', 'D-医科院')
D['yang'] = U(dom, 'content_30194800.html', 'D-杨汝岱')
D['mfa'] = U(dom, 't20261204_12073436', 'D-外交部记者会')
D['mfa2'] = U(dom, 'content_30194814.html', 'D-外交部科技和平')
D['moe'] = U(dom, 't20261204_1460941', 'D-教育部')
D['tunnel'] = U(dom, 'ARTI6DqYnFIv1HRfM9UagsQ8261205', 'D-安委会')
D['idc'] = U(dom, 'ARTIm075i68EuzcbOMlOUTwg261204', 'D-工信部IDC')
D['relic'] = U(dom, 'ARTI64rbuBdgXPUVzzf8cVcd261205', 'D-文物追索')
D['trade'] = U(dom, 'ARTI1keYZ1BbOQ6FBwXzxuOu261204', 'D-服务贸易')
D['fee'] = U(dom, 'content_7087987.htm', 'D-涉企收费')
D['fire'] = U(dom, 'content_7088003.htm', 'D-消防规划')

dom_order = [D['oy'], D['ding'], D['fr'], D['cams'],
             D['yang'],
             D['mfa'], D['mfa2'], D['moe'], D['tunnel'], D['idc'], D['relic'],
             D['trade'],
             D['fee'], D['fire']]

dom_exclude_urls = [
    U(dom, 't20261204_1410426', 'D-发改委黄河'),
    U(dom, 't20261205_527893227', 'D-滚装船'),
    U(dom, 'ARTIaNoKtmTHOJgHbNjU1xnh261205', 'D-86款APP'),
    U(dom, 'ARTIuoB6re0Thmn3pRoj0EDn261205', 'D-气象暴雪'),
    U(dom, 'ARTIwyNWAsDgXzcw3iILpZle261205', 'D-食品抽检'),
    U(dom, 'ARTIabVZPY2xWgHbt7udUbNJ261205', 'D-先进制造业集群'),
    U(dom, 'ARTIp9vmMTtkXvyc6Qqy5yK7261205', 'D-清洁能源'),
    U(dom, 'ARTIUXfujZ0EAFLb6mXPYWlB261204', 'D-证监会'),
    U(dom, '519391', 'D-最高法物业'),
]

# ---------- 覆盖校验 ----------
pool88 = [a for a in intl if (a.get('priority_score') or 0) >= 88]
covered = set(intl_exclude_urls) | {U_SAT, U_IPO, U_ARTEX, U_TSMC, U_TESLA, U_NYTAI, U_NLPM, U_BUDGET, U_ANTH}
missing = [a['url'] for a in pool88 if a['url'] not in covered]
assert not missing, f'国际 ≥88 未覆盖: {missing}'

pool80 = [a for a in dom if (a.get('priority_score') or 0) >= 80]
dcovered = set(dom_exclude_urls) | set(dom_order)
dmissing = [a['url'] for a in pool80 if a['url'] not in dcovered]
assert not dmissing, f'国内 ≥80 未覆盖: {dmissing}'

ov = {
    "date": TODAY,
    "skip_diplo": True,
    "intl_include": intl_include,
    "intl_exclude_urls": intl_exclude_urls,
    "intl_custom": intl_custom,
    "intl_order": intl_order,
    "dom_custom": [],
    "dom_exclude_urls": dom_exclude_urls,
    "dom_order": dom_order,
}
p = os.path.join(BASE, 'data/brief-override.json')
with open(p, 'w') as f:
    json.dump(ov, f, ensure_ascii=False, indent=2)
back = json.load(open(p))
assert back['date'] == TODAY and back['skip_diplo'] is True
assert len(back['intl_custom']) == 4 and len(back['dom_order']) == 14
print('OK  intl_custom=%d (urls=%d)  intl_exclude=%d  intl_include=%d  dom_order=%d  dom_exclude=%d' % (
    len(back['intl_custom']), sum(len(c['urls']) for c in back['intl_custom']),
    len(back['intl_exclude_urls']), len(back['intl_include']),
    len(back['dom_order']), len(back['dom_exclude_urls'])))
print('预期：国际 14 条（9 单条 + 4 综合 + 1 include），国内 14 条')

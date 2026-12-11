import json
from pathlib import Path

ROOT = Path('/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50')
JSON = ROOT / 'data/china-news.json'
data = json.loads(JSON.read_text(encoding='utf-8'))
today = data['archive']['2026-12-11']
assert len(today) in (54, 17), f'Expected 54 raw or 17 processed items, got {len(today)}'
if len(today) == 54:
    assert today[0]['title'].startswith('不断开创文艺事业'), 'Unexpected raw dataset'

collected = '2026-12-11 10:20:00'
items = [
    {
        'title': '中央经济工作会议在北京举行 习近平发表重要讲话',
        'url': 'https://www.gov.cn/yaowen/liebiao/202612/content_7088335.htm',
        'date': '2026-12-10', 'source': '中国政府网·要闻', 'category': '元首动态',
        'priority_score': 100, 'is_summit_level': True,
        'summary': '中央经济工作会议12月9日至10日在北京举行，习近平出席会议并发表重要讲话，李强作总结讲话。会议总结2026年经济工作，分析当前经济形势，部署2027年经济工作，强调坚持稳中求进工作总基调，把扩大内需和就业优先战略摆在突出位置，实施更加积极有效的财政政策和适度宽松的货币政策，并围绕培育内需、推动产业转型、统筹发展和安全、高水平开放、民生保障及近中远期问题作出系统部署。'
    },
    {
        'title': '王毅分别同法国外长、慕安会主席会谈会见',
        'url': 'https://www.gov.cn/yaowen/liebiao/202612/content_7088364.htm',
        'date': '2026-12-11', 'source': '中国政府网·要闻', 'category': '高层动态',
        'priority_score': 95, 'is_summit_level': False,
        'summary': '12月10日，中共中央政治局委员、外交部长王毅在北京同法国外长巴罗举行会谈，并会见慕尼黑安全会议主席伊辛格。王毅表示，中方始终从战略高度和长远角度看待中法关系，愿同法方密切各层级对话，深化航空航天、贸易投资、金融等领域合作；强调相互依存不是威胁，希望欧方坚持开放合作，避免正常合作泛安全化、政治化。巴罗表示法方坚持一个中国政策，愿通过对话磋商妥处分歧。'
    },
    {
        'title': '李鸿忠会见“2026中国中东欧政党对话”外方代表',
        'url': 'http://paper.people.com.cn/rmrb/pc/content/202612/11/content_30195813.html',
        'date': '2026-12-11', 'source': '人民日报', 'category': '高层动态',
        'priority_score': 95, 'is_summit_level': False,
        'summary': '中共中央政治局委员、全国人大常委会副委员长李鸿忠12月10日在京会见出席“2026中国中东欧政党对话”的外方代表。李鸿忠表示，中方愿同中东欧国家落实好双方领导人共识，深化政党、立法机构等交往，推动中国—中东欧国家合作和中欧关系健康稳定发展，并介绍了中共二十届五中全会主要情况。外方表示愿加强对话交流，促进各领域合作。'
    },
    {
        'title': '科技部新质生产力促进中心副主任刘志春接受纪律审查和监察调查',
        'url': 'https://news.cctv.com/2026/12/11/ARTI76nkjGm7WHqR0oIOrgS2261211.shtml',
        'date': '2026-12-11', 'source': '央视新闻', 'category': '人事任免',
        'priority_score': 87, 'is_summit_level': False,
        'summary': '据中央纪委国家监委网站消息，科技部新质生产力促进中心副主任刘志春涉嫌严重违纪违法，目前正接受中央纪委国家监委驻科技部纪检监察组纪律审查和福建省宁德市监察委员会监察调查。'
    },
    {
        'title': '国新办介绍中国加入世贸组织25周年有关情况',
        'url': 'https://www.gov.cn/yaowen/liebiao/202612/content_7088379.htm',
        'date': '2026-12-11', 'source': '中国政府网·要闻', 'category': '经贸动向',
        'priority_score': 85, 'is_summit_level': False,
        'summary': '国务院新闻办公室12月10日举行新闻发布会介绍中国加入世贸组织25周年有关情况。25年来，中国经济总量增长11倍多，货物贸易增长11倍多，服务贸易增长13倍多，利用外资稳居发展中国家首位；关税总水平由15.3%降至7.3%，低于入世承诺。中方表示将继续维护多边贸易体制，推动世贸组织改革，扩大高水平对外开放，与各方共享发展机遇。'
    },
    {
        'title': '商务部新闻发言人就欧盟发布“多元化欧盟”一揽子方案答记者问',
        'url': 'https://www.mofcom.gov.cn/xwfb/xwfyrth/art/2026/art_e74c1fc4b1f44cb983ad5aa238d362ae.html',
        'date': '2026-12-10', 'source': '商务部', 'category': '部委动态',
        'priority_score': 88, 'is_summit_level': False,
        'summary': '针对欧盟委员会发布“多元化欧盟”一揽子方案，商务部新闻发言人表示，欧方以增强经济安全、实现供应多元化为由提出多项经贸限制工具，将干扰正常贸易投资秩序、破坏公平竞争并影响产业链供应链稳定。中方强调相互依赖不是风险，脱钩断链只会损人不利己，希望欧方坚持自由贸易、保持市场开放，并将密切关注相关工具推进情况及对中方影响，坚决维护自身正当权益。'
    },
    {
        'title': '商务部就美国会将涉华消极法案纳入《2027财年国防授权法案》审议文本答记者问',
        'url': 'https://www.mofcom.gov.cn/xwfb/xwfyrth/art/2026/art_e4767e6410fc44da95233ef8c9a28790.html',
        'date': '2026-12-10', 'source': '商务部', 'category': '部委动态',
        'priority_score': 88, 'is_summit_level': False,
        'summary': '商务部新闻发言人表示，美国国会《2027财年国防授权法案》审议文本纳入多项涉华消极法案，计划进一步加严芯片和算力对华出口管制、胁迫第三方配合美对华设限，并威胁施加制裁和限制。中方对此强烈不满、坚决反对，敦促美方遵守国际经贸规则，尊重市场规律和商业安排，及时停止错误做法；如美方一意孤行，中方必将坚决采取措施予以反制。'
    },
    {
        'title': '2026年12月10日外交部发言人毛宁主持例行记者会',
        'url': 'https://www.mfa.gov.cn/fyrbt_673021/202612/t20261210_12076983.shtml',
        'date': '2026-12-10', 'source': '外交部', 'category': '部委动态',
        'priority_score': 85, 'is_summit_level': False,
        'summary': '外交部发言人毛宁在例行记者会上表示，中国已连续制定实施五期国家人权行动计划，愿同各方推动人权事业发展；对日本拟将“拒止能力”确立为防卫力量建设核心支柱，中方强调必须高度警惕、坚决遏止；针对美国众议院通过禁止进口中国汽车的法案，毛宁指出这种保护主义措施损害美国消费者利益，破坏全球产供链稳定。她还就中国台湾地区参与APEC、美国涉华人工智能法案等答问。'
    },
    {
        'title': '我国汽车1至11月出口量首次突破千万辆 新能源汽车占比过半',
        'url': 'https://news.cctv.com/2026/12/10/ARTIXVLpwf6fHbDXr62Kdymu261210.shtml',
        'date': '2026-12-10', 'source': '央视新闻', 'category': '经贸动向',
        'priority_score': 85, 'is_summit_level': False,
        'summary': '中国汽车工业协会12月10日发布数据，今年1至11月我国汽车出口1030.3万辆，同比增长62.4%，首次突破1000万辆，其中新能源汽车出口占比过半。11月汽车产销量环比均实现增长，新能源汽车销量占比持续提升，我国汽车出海实现数量和结构双突破。'
    },
    {
        'title': '国家体育总局印发《奥运争光计划纲要（2026—2035年）》',
        'url': 'https://www.gov.cn/lianbo/202612/content_7088358.htm',
        'date': '2026-12-10', 'source': '中国政府网', 'category': '政策发布',
        'priority_score': 80, 'is_summit_level': False,
        'summary': '国家体育总局日前印发《奥运争光计划纲要（2026—2035年）》，围绕完善竞技体育新型举国体制、优化项目结构布局等提出35条举措。纲要提出，到2035年实现奥运会等世界大赛成绩稳定保持世界前列，优势项目、基础大项、“三大球”以及夏季、冬季项目全面均衡发展，并部署优势项目荣耀、基础大项强基、“三大球”振兴、新兴项目突破和冬季项目跃升等工程。'
    },
    {
        'title': '崇太长江隧道贯通 未来高铁约两分钟下穿长江',
        'url': 'https://news.cctv.com/2026/12/10/ARTIKgEkdeYIgc1HasKzeZI0261210.shtml',
        'date': '2026-12-10', 'source': '央视新闻', 'category': '经贸动向',
        'priority_score': 85, 'is_summit_level': False,
        'summary': '12月10日，沪渝蓉高铁沪宁段关键控制性工程——崇太长江隧道在江苏太仓贯通。隧道全长14.25公里，连接上海崇明与江苏太仓，设计时速350公里，由国产世界最大直径高铁盾构机“领航号”独头掘进。建成运营后，高铁将首次实现过江不减速，并结束我国第三大岛崇明岛不通铁路的历史，助力长江经济带和长三角一体化发展。'
    },
    {
        'title': '自然资源部印发《关于进一步推进海域分层立体利用的通知》',
        'url': 'https://gi.mnr.gov.cn/202612/t20261210_2944567.html',
        'date': '2026-12-10', 'source': '自然资源部', 'category': '政策发布',
        'priority_score': 80, 'is_summit_level': False,
        'summary': '自然资源部发布《关于进一步推进海域分层立体利用的通知》，明确除填海造地用海外，新设立和续期的跨海桥梁、海上风电、海上光伏、温（冷）排水、养殖、海底电缆管道、海底隧道等7类用海活动原则上分层立体设权。通知从分类设权、规划引领、用海论证、审批、海域使用金征收、不动产登记和监管等方面提出要求，推进“一海多用”和海域三维地籍管理。'
    },
    {
        'title': '中央财政安排5.23亿元助力畜牧业生产平稳越冬',
        'url': 'https://ysxw.cctv.cn/article.html?toc_style_id=feeds_default&item_id=4453478260829858549&channelId=1119',
        'date': '2026-12-10', 'source': '央视新闻', 'category': '经贸动向',
        'priority_score': 72, 'is_summit_level': False,
        'summary': '财政部会同农业农村部近日下达中央财政农业生产防灾救灾资金5.23亿元，重点支持内蒙古、西藏、青海等8个牧区省（自治区）开展越冬饲草料储备等工作，对购买、调运饲草料给予适当补助，帮助牧区增强防灾减灾能力，保障畜牧业生产平稳越冬。'
    },
    {
        'title': '前11个月全国跨省异地就医直接结算3.4亿人次',
        'url': 'https://my-h5news.app.xinhuanet.com/h5/article.html?articleId=20261210736de2b793c14a88a704174edf7f1a03',
        'date': '2026-12-10', 'source': '新华社', 'category': '部委动态',
        'priority_score': 85, 'is_summit_level': False,
        'summary': '国家医保局12月10日发布数据，今年1至11月全国跨省异地就医直接结算3.4亿人次，减少群众垫付2007.58亿元；同期职工医保个人账户资金省内共济574.78亿元。医保钱包2.0版上线后，职工医保个人账户全国跨省共济全面实现，截至12月7日跨省共济超434.28万人次、共济资金30.96亿元。'
    },
    {
        'title': '中国电商物流指数连续四个月环比上升',
        'url': 'https://www.gov.cn/yaowen/liebiao/202612/content_7088359.htm',
        'date': '2026-12-10', 'source': '中国政府网·要闻', 'category': '经贸动向',
        'priority_score': 85, 'is_summit_level': False,
        'summary': '中国物流与采购联合会12月10日发布，11月份中国电商物流指数为112.3点，环比回升0.2点，8月以来连续四个月保持环比上升。供给端库存周转率、物流时效、履约率、人员和实载率指数均有回升，物流时效指数升至104.5点、创2022年以来新高；家电、手机数码、服装服饰仍是消费基本盘，人工智能相关产品成为新热点。'
    },
    {
        'title': '731部队从日企大量采购细菌战设备档案首次公开',
        'url': 'http://world.people.com.cn/n1/2026/1211/c1002-40849295.html',
        'date': '2026-12-11', 'source': '人民日报', 'category': '部委动态',
        'priority_score': 85, 'is_summit_level': False,
        'summary': '哈尔滨市档案馆与侵华日军第七三一部队罪证陈列馆12月10日联合公布15件、75页罪证档案，形成于1940年至1942年，记录731部队通过日本特殊工业株式会社订购血清干燥机、高压灭菌器、药液喷雾车、野战细菌检索车等设备的往来信函及报价、付款、运输材料，揭示日本商界与军队在细菌战设备和细菌武器研制中的“军商协同犯罪”链条。'
    },
    {
        'title': '世界首个350兆瓦压缩空气储能项目并网发电',
        'url': 'https://www.stdaily.com/web/gdxw/2026-12/10/content_627924.html',
        'date': '2026-12-10', 'source': '科技日报', 'category': '经贸动向',
        'priority_score': 85, 'is_summit_level': False,
        'summary': '12月10日，世界首个350兆瓦级压缩空气储能电站“能储一号”在山东泰安肥城首次并网成功，正式接入山东电网。项目总投资21亿元，建设1台350兆瓦盐穴型非补燃式机组，日储能8小时、释能4小时，系统综合效率超过70%，年发电4.64亿千瓦时，可满足20万户家庭用电，标志着我国打通350兆瓦压气储能全套技术路线。'
    },
]

for x in items:
    x['collectedAt'] = collected

# Cross-period URL and normalized-title duplicate guard.
def norm_title(s):
    return ''.join(ch for ch in s.lower() if ch.isalnum())
history_urls, history_titles = set(), set()
for day, arr in data['archive'].items():
    if day == '2026-12-11':
        continue
    for old in arr:
        history_urls.add(old.get('url'))
        history_titles.add(norm_title(old.get('title', '')))
for x in items:
    assert x['url'] not in history_urls, f"Historical URL duplicate: {x['title']}"
    assert norm_title(x['title']) not in history_titles, f"Historical title duplicate: {x['title']}"

# Stable ordering: score desc, then original editorial order.
items.sort(key=lambda x: -x['priority_score'])
data['archive']['2026-12-11'] = items
data['today'] = '2026-12-11'
data['todayCount'] = len(items)
data['lastUpdated'] = '2026-12-11 10:20'
data['dates'] = sorted(data['archive'].keys(), reverse=True)
data['stats'] = {
    'totalArticles': sum(len(v) for v in data['archive'].values()),
    'dateCount': len(data['archive']),
    'latestDate': data['today'],
    'summitCount': sum(1 for arr in data['archive'].values() for x in arr if x.get('is_summit_level')),
}
JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'Postprocessed: 54 -> {len(items)}')
print('Categories:', {c: sum(1 for x in items if x['category'] == c) for c in sorted({x['category'] for x in items})})
print('>=85:', sum(1 for x in items if x['priority_score'] >= 85), '/', len(items))
print('Stats:', data['stats'])

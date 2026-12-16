# -*- coding: utf-8 -*-
"""国内新闻看板后处理 2026-12-16
删除 G20 跨期旧闻/评论员文章/地震衍生稿/空摘要 zaobao/AI跨版/栏目软稿，
补录联播快讯+早报漏采的重要新闻，重写 161 字截断摘要。
"""
import json, hashlib, sys

P = 'data/china-news.json'
TODAY = '2026-12-16'
YESTERDAY = '2026-12-15'

with open(P, encoding='utf-8') as f:
    d = json.load(f)

arc = d['archive']
hist_keys = [k for k in arc if k != TODAY]
hist_hash = {k: hashlib.md5(json.dumps(arc[k], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
             for k in hist_keys}

items = arc[TODAY]
sample_collected = items[0]['collectedAt']


def find(kw):
    hit = [x for x in items if kw in x.get('title', '')]
    if not hit:
        print('!! 未找到关键词:', kw); sys.exit(2)
    return hit[0]


def make(kw, **over):
    x = dict(find(kw))
    x.update(over)
    return x


final = []

# ===== 元首动态 100 =====
final.append(make('习近平会见巴西总统卢拉',
    url='https://www.gov.cn/yaowen/liebiao/202612/content_7089061.htm',
    date='2026-12-16', category='元首动态', priority_score=100, is_summit_level=True,
    source='中国政府网·要闻',
    summary='当地时间12月15日，国家主席习近平在迈阿密出席二十国集团峰会期间会见巴西总统卢拉。两国元首就深化中巴全面战略伙伴关系、加强关键矿产等领域合作深入交换意见。中国和巴西是全球前两大稀土储量国，双方一致同意秉持互利共赢原则，推动绿色矿产价值链合作，共同维护全球产业链供应链稳定畅通，携手应对全球性挑战。（来源：新华社/中国政府网）'))

final.append(make('习近平继续出席二十国集团领导人第二十一次峰会',
    url='https://www.gov.cn/yaowen/liebiao/202612/content_7089047.htm',
    date='2026-12-16', category='元首动态', priority_score=100, is_summit_level=True,
    source='中国政府网·要闻',
    summary='当地时间12月15日，国家主席习近平在迈阿密继续出席二十国集团领导人第二十一次峰会，围绕“能源富足”和“创新”议题发表重要讲话。习近平就能源合作提出四点主张：大力提高能源可及性、切实维护能源安全、稳步推进能源转型、积极开展矿产合作，并表示中国已建成全球最大可再生能源体系。在创新议题上，习近平强调人工智能应秉持以人为本、向上向善理念，确保始终成为人类可控可信工具；中国已发起成立世界人工智能合作组织，将建设“新兴技术治理联合研究中心”，未来3年向发展中国家提供100个科创人才交流项目。（来源：新华社/中国政府网）'))

# 补录：习特会晤（今日最重磅，替换央视 35 字视频栏目稿）
final.append({
    'title': '习近平同美国总统特朗普举行会晤',
    'url': 'https://www.news.cn/world/20261216/28ce3dfcaf504e89b5646d505eade02e/c.html',
    'date': '2026-12-15', 'source': '新华社', 'category': '元首动态',
    'priority_score': 100, 'is_summit_level': True, 'collectedAt': sample_collected,
    'summary': '当地时间12月15日晚，国家主席习近平在迈阿密同美国总统特朗普举行会晤。从5月的北京、9月的华盛顿、11月的深圳到12月的迈阿密，这是2026年两国元首第四次面对面会晤。会晤开始前，特朗普总统在会场外迎候习近平主席。（来源：新华社）'
})

# ===== 高层动态 95 =====
final.append(make('刘国中在第四次全国农业普查工作视频会议上强调',
    url='https://www.gov.cn/yaowen/liebiao/202612/content_7089030.htm',
    date='2026-12-15', category='高层动态', priority_score=95, is_summit_level=False,
    source='中国政府网·要闻',
    summary='12月15日，第四次全国农业普查工作视频会议召开，国务院副总理刘国中出席会议并强调，要高质量完成第四次全国农业普查任务。第四次全国农业普查是一项重大国情国力调查，每10年开展一次，将于2027年1月1日正式启动现场登记。会议要求各地各部门压实责任、精心组织，确保普查数据真实准确，全面摸清我国农业、农村、农民基本情况。（来源：新华社/中国政府网）'))

final.append(make('李强签署国务院令',
    url='https://www.gov.cn/yaowen/liebiao/202612/content_7088997.htm',
    date='2026-12-15', category='高层动态', priority_score=95, is_summit_level=False,
    source='中国政府网·要闻',
    summary='国务院总理李强日前签署国务院令，公布《生产安全事故隐患排查治理条例》，自2027年1月1日起施行。《条例》明确事故隐患排查治理闭环管理要求，严格规范外包安全管理，强调生产经营单位应当对重大事故隐患进行重点排查，并按规定报告、治理和验收，压实生产经营单位主体责任，防范遏制重特大生产安全事故。（来源：新华社/中国政府网）'))

final.append(make('赵乐际对阿尔及利亚进行正式友好访问',
    url='https://www.news.cn/world/20261215/6dd4276e525b4ef59217f214a4d0a586/c.html',
    date='2026-12-15', category='高层动态', priority_score=95, is_summit_level=False,
    source='新华社',
    summary='应阿尔及利亚国民议会议长布费德什邀请，全国人大常委会委员长赵乐际12月12日至14日对阿尔及利亚进行正式友好访问，在阿尔及尔会见阿尔及利亚总统特本，同民族院议长纳斯里、国民议会议长布费德什分别举行会谈。赵乐际转达了习近平主席的诚挚问候，表示中方愿巩固基础设施建设、能源矿产、信息通信等传统优势领域合作，拓展人工智能、数字经济等新兴领域合作。阿方表示坚定恪守一个中国原则。（来源：新华社）'))

# 补录：民主党派“四新”“三好”表彰大会（联播正片第6条，王沪宁出席）
final.append({
    'title': '民主党派、无党派人士“四新”“三好”评选表彰大会在京召开 王沪宁出席并讲话',
    'url': 'https://cpc.people.com.cn/n1/2026/1215/c64094-40851986.html',
    'date': '2026-12-15', 'source': '新华社', 'category': '高层动态',
    'priority_score': 95, 'is_summit_level': False, 'collectedAt': sample_collected,
    'summary': '12月15日，第一届民主党派、无党派人士“四新”、“三好”评选表彰大会在北京召开。中共中央政治局常委、全国政协主席王沪宁出席并讲话，强调要坚持好、发展好、完善好中国新型政党制度，持续加强民主党派、无党派人士自身建设，激发广大成员奋进“十五五”。李干杰主持大会，100个先进集体、100名先进个人和100项履职尽责优秀成果受到表彰。（来源：新华社）'
})

# ===== 部委动态 85 =====
final.append(make('会宁5.8级地震 | 抢险救援工作全力展开',
    date='2026-12-15', category='部委动态', priority_score=85, is_summit_level=False))

# 补录：用电负荷创冬季新高（今日早报/联播重点，脚本漏采）
final.append({
    'title': '国家能源局：今冬全国用电负荷首创冬季新高',
    'url': 'https://news.cctv.com/2026/12/16/ARTICXjjRuHo8fAkYSs2yGAg261216.shtml',
    'date': '2026-12-15', 'source': '央视新闻', 'category': '部委动态',
    'priority_score': 85, 'is_summit_level': False, 'collectedAt': sample_collected,
    'summary': '国家能源局发布数据显示，12月15日全国最大电力负荷达到14.53亿千瓦，今冬首次突破历史度冬极值。12月以来全国电力负荷迅速抬升，相隔一周连续迈过13亿、14亿千瓦大关。入冬以来，西北、西藏、甘肃、宁夏、蒙西等11个区域、省级电网负荷累计44次创历史新高。目前燃料供应充足，电煤库存可用30天，各地电力供应平稳有序。（来源：央视新闻/国家能源局）'
})

# 补录：海牛Ⅲ号世界纪录（重大科技突破，脚本漏采）
final.append({
    'title': '“海牛Ⅲ号”刷新世界纪录 我国全海深钻探装备研制取得新突破',
    'url': 'https://news.cctv.com/2026/12/15/ARTIbjctrTMkqZTm1e7ZlhrR261215.shtml',
    'date': '2026-12-15', 'source': '央视新闻', 'category': '部委动态',
    'priority_score': 85, 'is_summit_level': False, 'collectedAt': sample_collected,
    'summary': '记者从湖南科技大学获悉，在国家重点研发计划支持下，由湖南科技大学牵头研发的世界首套全海深海底取芯钻机系统“海牛Ⅲ号”圆满完成海上试验。此次海试历时23天，在太平洋7681米至7742.5米水深完成4个试验孔钻探，将世界深海地质钻探最大作业水深推进至7742.5米，超越日本“地球号”钻探船7608米纪录，并世界首次在水深7733米大洋底钻获洋壳硬岩样品。（来源：央视新闻）'
})

# ===== 政策发布 80 =====
final.append(make('4份关于地下矿藏的文件印发',
    date='2026-12-15', category='政策发布', priority_score=80, is_summit_level=False))

final.append(make('国务院关于《国家重要江河（太湖）流域防洪规划》的批复',
    url='https://www.gov.cn/zhengce/content/202612/content_7089018.htm',
    date='2026-12-15', category='政策发布', priority_score=80, is_summit_level=False,
    source='中国政府网',
    summary='国务院批复《国家重要江河（太湖）流域防洪规划》，原则同意该规划并认真组织实施。规划提出，到2035年太湖流域建成与长江经济带发展、长三角一体化发展相适应的现代化流域防洪减灾体系，流域防洪标准达到100年一遇，能够总体安全防御与1999年实况相当的洪水。按照“蓄泄兼筹、扩排增效、洪涝同治、协同联调”策略，完善洪水北排长江、东出黄浦江、南排杭州湾的工程布局。（来源：中国政府网）'))

# 补录：认证认可“十五五”规划（联播快讯漏采）
final.append({
    'title': '市场监管总局发布《认证认可检验检测优质高效发展“十五五”规划》',
    'url': 'https://www.cnr.cn/newscenter/native/gd/kx/20261215/t20261215_527904638.shtml',
    'date': '2026-12-15', 'source': '央广网', 'category': '政策发布',
    'priority_score': 80, 'is_summit_level': False, 'collectedAt': sample_collected,
    'summary': '12月15日，市场监管总局召开专题新闻发布会，解读《认证认可检验检测优质高效发展“十五五”规划》。规划提出到2030年进一步完善统一管理、共同实施、权威公信、通用互认的认证认可检验检测体系，行业服务营收总额由2025年的6000亿元增至8000亿元。“十五五”期间将面向新能源、生物医药、人形机器人、低空经济等战略性新兴产业开发适配检测方法和认证制度。（来源：央广网/市场监管总局）'
})

# ===== 经贸动向 85 =====
final.append(make('国家统计局：11月份经济运行总体平稳',
    url='https://www.gov.cn/lianbo/202612/content_7088948.htm',
    date='2026-12-15', category='经贸动向', priority_score=85, is_summit_level=False,
    source='中国政府网·要闻',
    summary='国家统计局发布数据显示，11月份国民经济运行总体平稳，动能向新、结构向优态势明显。11月全国规模以上工业增加值同比增长4.6%，环比增长0.31%，其中工业机器人产量同比增长17.2%。前11个月规模以上工业增加值同比增长5.2%，服务业生产指数同比增长4.6%，社会消费品和服务零售总额同比增长2.5%，主要指标保持平稳增长，为实现全年主要预期目标打下坚实基础。（来源：国家统计局/中国政府网）'))

final.append(make('1—11月金融总量稳定增长',
    date='2026-12-15', category='经贸动向', priority_score=85, is_summit_level=False))

# ============ 校验 ============
def fingerprint(x):
    return (x['title'][:30], x['source'])

errs = []
if not (5 <= len(final) <= 30):
    errs.append(f'今日条数 {len(final)} 超出 5-30')
scores = [x['priority_score'] for x in final]
if sum(1 for s in scores if s == 100) < 1:
    errs.append('100分元首级 <1')
hi = sum(1 for s in scores if s >= 85) / len(final)
if hi < 0.5:
    errs.append(f'≥85占比 {hi:.0%} <50%')

for x in final:
    if x.get('collectedAt') != sample_collected:
        errs.append(f"collectedAt异常: {x['title'][:20]}")
    if x.get('date', '') < YESTERDAY:
        errs.append(f"date<昨天: {x['title'][:20]} {x.get('date')}")
    for k in ('title', 'url', 'date', 'source', 'category', 'summary', 'priority_score'):
        if not x.get(k):
            errs.append(f'字段缺失 {k}: {x["title"][:20]}')
    if len(x['title']) < 8:
        errs.append(f'标题过短: {x["title"]}')
    if len(x['summary']) < 80:
        errs.append(f'摘要过短 {len(x["summary"])}: {x["title"][:20]}')
    if 'nbsp' in x['summary'].lower():
        errs.append(f'裸实体: {x["title"][:20]}')
    if 'tv.cctv' in x['url']:
        errs.append(f'视频页URL: {x["title"][:20]}')

seen = set()
for x in final:
    fp = fingerprint(x)
    if fp in seen:
        errs.append(f'重复: {fp}')
    seen.add(fp)
urls = [x['url'] for x in final]
if len(urls) != len(set(urls)):
    errs.append('重复URL')
# gov.cn要闻 boost 校验
for x in final:
    if x['source'] == '中国政府网·要闻':
        cat = x['category']
        need = {'元首动态': 100, '高层动态': 95, '重要会议': 88, '人事任免': 87,
                '部委动态': 88, '经贸动向': 85, '政策发布': 80}[cat]
        if x['priority_score'] < need:
            errs.append(f"gov要闻boost不足 {cat} {x['priority_score']}<{need}: {x['title'][:20]}")

if errs:
    print('=== 校验失败 ===')
    for e in errs: print(' -', e)
    sys.exit(3)

# 历史版面哈希复核
for k in hist_keys:
    h = hashlib.md5(json.dumps(arc[k], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    if h != hist_hash[k]:
        print('!! 历史版面被改动:', k); sys.exit(4)

# 写回
arc[TODAY] = final
d['today'] = TODAY
d['todayCount'] = len(final)
allitems = [it for k in arc for it in arc[k]]
d['stats']['totalArticles'] = len(allitems)
d['stats']['dateCount'] = len(arc)
d['stats']['latestDate'] = TODAY
d['stats']['summitCount'] = sum(1 for it in allitems if it.get('is_summit_level'))
with open(P, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

from collections import Counter
print('=== 后处理完成 ===')
print('最终条数:', len(final))
print('分类分布:', dict(Counter(x['category'] for x in final)))
print('分数分布:', dict(Counter(x['priority_score'] for x in final)))
print('100分:', sum(1 for s in scores if s == 100), '| ≥85:', f'{hi:.0%}')
print('最短摘要:', min(len(x['summary']) for x in final), '字')
print('全库总条数:', len(allitems), '| summitCount:', d['stats']['summitCount'])
print('历史版面哈希全部未变:', len(hist_keys), '个')

#!/usr/bin/env python3
"""2026-12-01 信息日报 override 构建（免确认直发第 41 期）"""
import json, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
TODAY = '2026-12-01'

intl = json.load(open(os.path.join(DATA, 'news-data.json')))
dom = json.load(open(os.path.join(DATA, 'china-news.json')))
I = intl['archive'][TODAY]
D = dom['archive'][TODAY]


def find(items, frag):
    hits = [x for x in items if frag in (x.get('url') or '')]
    assert len(hits) == 1, (frag, len(hits))
    return hits[0]


def U(items, *frags):
    return [find(items, f)['url'] for f in frags]


# ---------- 国际综合 ----------
S2 = dict(
    title='金正恩访华：国事访问启动，外媒聚焦会谈议程与 G20 前的中朝对表',
    title_en='Kim Jong Un in China for State Visit at Xi\'s Invitation',
    category='中国外交', source='综合', priority_score=1000,
    urls=U(I, 'ft.com/content/f8c9d39f', 'bloomberg.com/news/articles/2026-11-30/kim-jong-un-heads-to-china',
           'scmp.com/news/china/diplomacy/article/3376313',
           'nytimes.com/2026/11/29/world/asia/kim-jong-un-north-korea-china-visit',
           'nytimes.com/2026/11/30/world/asia/north-korea-kim-jong-un-china-summit'),
    items=[
        {'media': '金融时报', 'title': 'North Korea\'s Kim Jong Un in China for talks with Xi Jinping'},
        {'media': '彭博社', 'title': 'Kim Jong Un Heads to China for State Visit at Xi\'s Invite'},
        {'media': '南华早报 · 时机解读', 'title': 'Is North Korean leader Kim Jong-un\'s China trip linked to the Xi-Trump summit?'},
        {'media': '纽约时报', 'title': 'North Korean Leader Kim Jong Un to Visit China'},
        {'media': '纽约时报 · 议程解读', 'title': 'Why Is Kim Jong-un Going to China, and What\'s in It for Xi?'},
    ],
    summary=(
        '中联部11月30日宣布，应习近平总书记邀请，朝鲜劳动党总书记、国务委员长金正恩将对中国进行国事访问；'
        '外交部发言人郭嘉昆同日介绍安排：两党总书记将举行会谈，就中朝关系及共同关心的问题交换意见，'
        '中方还将举行欢迎仪式和欢迎宴会，具体情况将及时发布。金融时报12月1日报道金正恩已抵华与习近平会谈，'
        '中方尚未发布会谈消息。外媒把此访读作一次时机明确的战略对表：南华早报指出，行程夹在11月深圳中俄美三方峰会'
        '与12月迈阿密G20之间，为双方都提供了杠杆——金正恩在拒绝特朗普面对面会晤提议数周后转向北京，'
        '既可对齐口径，也可试探华盛顿底线；纽约时报的分析则从习近平一侧切入，认为这既是展示对朝影响力的机会，'
        '也在G20前增加了对美谈判筹码，而朝方在对美关系冻结期寻求的是经济与安全支撑。'
        '此访紧接金正恩10月访问丹东之后，中方在记者会上被问及频次问题时仅重申「山水相连的社会主义友好邻邦」定位。'
    ),
)

S3 = dict(
    title='中方对腿式机器人实施出口管制：军民两用门槛明确，12月29日起实施',
    title_en='China Imposes Export Controls on Legged Robots, Citing Military End-Use',
    category='中美博弈', source='综合', priority_score=1000,
    urls=U(I, 'scmp.com/tech/tech-war/article/3376332', 'ft.com/content/0d6a477b'),
    items=[
        {'media': '南华早报', 'title': 'China imposes new robot export controls as tech rivalry with US intensifies'},
        {'media': '金融时报', 'title': 'China controls export of \'legged\' robots with possible military use'},
    ],
    summary=(
        '商务部、海关总署11月30日发布2026年第63号公告，依据《出口管制法》对部分腿式机器人及相关软件、技术实施出口管制，'
        '自12月29日起正式实施，此前已向建立出口管制对话机制的有关国家和地区通报。管制门槛写得很具体：'
        '满载总重不低于80公斤，或能在55摄氏度以上、零下30摄氏度以下稳定工作，具备电台或卫星通讯能力、'
        '最大速度不低于20公里每小时的足式机器人纳入清单，轮足式门槛为25公里每小时、续航25公里；'
        '一体化关节、灵巧手、专用软件与十类技术同步受限。商务部新闻发言人表示，相关物项可用于侦察、排爆，'
        '军民两用属性明显。金融时报将其读作北京在先进技术领域「构建卡点」的最新动作，'
        '南华早报则把它放进中美技术竞争持续升温的线索里，视之为北京在先进制造领域新增的一处管制节点。'
    ),
)

S4 = dict(
    title='英伟达在黄仁勋作证前推出合规新举措：核验算力买家身份，全球适用数据中心许可规则',
    title_en='Nvidia Rolls Out New Compliance Measures Ahead of Huang\'s Congressional Testimony',
    category='中美博弈', source='综合', priority_score=1000,
    urls=U(I, 'ft.com/content/694649bf', 'bbc.com/news/articles/c6174w90yr4eo',
           'aljazeera.com/news/2026/11/30/nvidia-touts-new-export-control',
           'washingtonpost.com/technology/2026/11/30/nvidia-is-hiring-top-executive'),
    items=[
        {'media': '金融时报', 'title': 'Nvidia launches new measures to better comply with US export controls'},
        {'media': 'BBC', 'title': 'Three questions facing Nvidia\'s Jensen Huang as he appears before Congress'},
        {'media': '半岛电视台', 'title': 'Nvidia touts new export control as Huang readies for US Congress hearings'},
        {'media': '华盛顿邮报', 'title': 'Nvidia is hiring a top executive to be its in-house export cop'},
    ],
    summary=(
        '英伟达11月30日宣布一揽子「国家安全与出口管制合规计划」，赶在首席执行官黄仁勋赴国会作证前一天落地。'
        '措施包括：要求转售算力的新型云服务商使用专用工具核验先进芯片最终用户的身份与所在地；'
        '把美国商务部针对受限国家（含中国）数据中心的许可规则扩展适用于全球；支持国会立法限定可出口至'
        '「受关注国家」的芯片种类与数量；并新设合规与安全高级岗位，其中一名高管专司内部出口管制，统筹芯片流向追踪。'
        '黄仁勋定于12月1日出席众议院外交事务委员会、中共问题特别委员会与情报特别委员会的闭门听证，'
        '周四还将出席参议院银行委员会的公开听证。BBC 归纳的三条主线是：他与新加坡 Megaspeed 前负责人'
        '此前因私人关系受到美方审查关注，而 Megaspeed 是英伟达在东南亚最大的芯片买家，是否存在转运风险、'
        '是否危及国家安全；公司治理与企业文化；以及这家市值巨头为何没有清晰的继任安排。'
        '半岛电视台指出，黄仁勋长期游说放宽对华芯片销售，此番转向合规强硬立场，是在丑闻与国会审查压力下的重大转变。'
    ),
)

S5 = dict(
    title='Anthropic 推迟下一代模型发布，两家头部实验室掌门人同声呼吁给前沿 AI 设「速度上限」',
    title_en='Anthropic Delays Next Model as AI Chiefs Urge Congress to Slow Frontier Development',
    category='AI·科技', source='综合', priority_score=1000,
    urls=U(I, 'washingtonpost.com/technology/2026/11/30/anthropic-ceo-says-congress',
           'ft.com/content/834ac613',
           'bloomberg.com/news/articles/2026-11-30/anthropic-delays-new-model-urges-rules-to-slow-ai-development',
           'aljazeera.com/news/2026/11/30/anthropic-delays-ai-model-release'),
    items=[
        {'media': '华盛顿邮报', 'title': 'Anthropic CEO says Congress should act to slow down self-improving AI'},
        {'media': '金融时报', 'title': 'Anthropic delays next model to improve safety'},
        {'media': '彭博社', 'title': 'Anthropic, OpenAI CEOs Call for Reining in Advanced AI Systems'},
        {'media': '半岛电视台', 'title': 'Anthropic delays AI model release to focus on safer technology'},
    ],
    summary=(
        'Anthropic 11月30日宣布把下一代模型的发布「至少」推迟六周，理由是安全评估与红队测试尚未完成；'
        '同一天，公司首席执行官达里奥·阿莫代在华盛顿呼吁国会为自我改进型 AI 立法，建议设定某种开发「速度上限」，'
        '防止模型过快构建自身后继系统。彭博社报道，OpenAI 掌门人同日发出方向一致的呼吁，'
        '主张为前沿模型开发设定节奏与安全门槛——两家最直接竞争对手在监管议题上罕见同调。'
        '这一组合动作发生在业界对 AI 能力跃升的争论升温之际：一方面算力与资本开支持续膨胀，'
        '另一方面头部实验室开始公开承认能力边界与风险不可控部分，主动把节奏交出一部分给立法程序。'
        '对产业界而言，短期影响是新模型迭代时间表的不确定性；对政策面而言，则是「实验室自律」'
        '能否替代强制监管这一老问题被再次摆上桌面。'
    ),
)

# ---------- 国际单条补充（低于 88 分，按需纳入） ----------
INCLUDE = U(I,
            'bloomberg.com/news/articles/2026-12-01/with-trainium4-chips',
            'scmp.com/news/china/diplomacy/article/3376309',
            'nytimes.com/2026/11/30/us/politics/trump-family-nvidia-investments',
            'bloomberg.com/news/newsletters/2026-11-30/trump-s-new-tariffs',
            'bloomberg.com/news/articles/2026-11-30/moody-s-sees-1-trillion-ai-spending-boom')

# ---------- 国际剔除（不收录） ----------
EXCLUDE_INTL = U(I,
                 'scmp.com/news/china/military/article/3376324',          # 解放军报批日本扩军（评论类）
                 'nytimes.com/2026/11/30/business/taiwan-chips-industrial-policy',  # 台湾经验芯片（评论）
                 'bloomberg.com/news/articles/2026-12-01/nvidia-ceo-to-avoid-intelligence-committee',  # 与半岛听证安排矛盾
                 'spacex-other-firms-cut-from-golden-dome',
                 'bloomberg.com/news/articles/2026-12-01/uk-minister-s-trip',
                 'bloomberg.com/news/features/2026-11-30/singapore-ai-firms',
                 'china-cracks-down-on-cross-border-betting',
                 'secretary-rubios-travel-to-belgium',
                 'scmp.com/week-asia/politics/article/3376334',
                 'scmp.com/business/china-business/article/3376237',
                 'scmp.com/economy/china-economy/article/3376253',
                 'gaza-board-of-peace-trump',
                 'us-paid-over-3-000-energy-department',
                 'stock-market-today-dow-s-p-live-updates',
                 'japan-s-firms-boost-spending',
                 'white-house-appoints-brenner',
                 'packed-airports-and-record-holiday-sales',
                 'nominations-sent-to-the-senate',
                 'summit-soars-after-cancer-drug',
                 'ai-finds-theoretical-weakness',
                 'anthropic-says-cryptography-findings')

# ---------- 国内综合：两自治区党委换届 ----------
D1 = dict(
    title='内蒙古、广西两自治区党委换届：王伟中、陈刚分别当选党委书记',
    category='人事任免', source='综合',
    urls=U(D, 'rmrb/pc/content/202612/01/content_30194045', 'rmrb/pc/content/202612/01/content_30194046'),
    items=[
        {'media': '人民日报', 'title': '王伟中当选中共内蒙古自治区委员会书记'},
        {'media': '人民日报', 'title': '陈刚当选中共广西壮族自治区委员会书记'},
    ],
    summary=(
        '中共内蒙古自治区第十二届委员会第一次全体会议与广西壮族自治区第十三届委员会第一次全体会议'
        '均于11月30日举行，分别选举王伟中、陈刚为自治区党委书记。内蒙古方面，包钢（蒙古族）、时光辉当选'
        '自治区党委副书记，自治区党委常委还包括王子联、包献华、于会文（满族）、隋青（女）等；'
        '广西方面，韦韬（壮族）、王心富当选自治区党委副书记，常委还包括蔡允革、苗庆旺、谭丕创、'
        '廖志伟（壮族）、张冬云、刘艳红（女）、曹志强等。两自治区换届同日落定，'
        '延续了本月省级党委换届密集完成的节奏。'
    ),
)

# ---------- 国内剔除 ----------
EXCLUDE_DOM = U(D,
                'content_7087587.htm',                              # 金正恩将访华（11-30 期已发）
                'nea.gov.cn/20261126',                              # 电力交易电量（11-26 发布，窗口外旧闻）
                'content_7087692.htm',                              # 刘海星署名文章（161 字截断，理论文章）
                'ysxw.cctv.cn/article.html',                        # 网售工业品规定（聚合页无正文，民生类）
                'ARTIb3P5QSn5tdgM8Ax0DJoE261201')                   # 交通运输（72 分）

# 综合条原 URL 全部并入 exclude（custom 不参与去重，必须显式排除）
EXCLUDE_INTL = EXCLUDE_INTL + [u for c in [S2, S3, S4, S5] for u in c['urls']]
EXCLUDE_DOM = EXCLUDE_DOM + D1['urls']

ov = {
    'date': TODAY,
    'skip_diplo': True,
    'intl_include': INCLUDE,
    'intl_exclude_urls': EXCLUDE_INTL,
    'intl_custom': [S2, S3, S4, S5],
    'dom_exclude_urls': EXCLUDE_DOM,
    'dom_custom': [D1],
    'dom_order': D1['urls'][:1],
}

# 校验：所有 URL 必须能在对应数据集中找到
all_intl = {x.get('url') for x in I}
all_dom = {x.get('url') for x in D}
for u in INCLUDE + EXCLUDE_INTL + [u for c in [S2, S3, S4, S5] for u in c['urls']]:
    assert u in all_intl, 'INTL MISS: ' + u
for u in EXCLUDE_DOM + D1['urls']:
    assert u in all_dom, 'DOM MISS: ' + u

# 交叉检查：综合条原 URL 必须同时进 exclude，且不残留在 include
ex_all = set(EXCLUDE_INTL)
for c in [S2, S3, S4, S5]:
    for u in c['urls']:
        assert u in ex_all, 'custom url not excluded: ' + u
assert not (set(INCLUDE) & ex_all), 'include/exclude 冲突'

out = os.path.join(DATA, 'brief-override.json')
if os.path.exists(out) and not os.path.exists(out + '.bak-20261130'):
    os.system(f'cp "{out}" "{out}.bak-20261130"')
json.dump(ov, open(out, 'w'), ensure_ascii=False, indent=2)
json.load(open(out))  # 回读校验
print('OK intl_custom', len(ov['intl_custom']), '| include', len(INCLUDE),
      '| intl_exclude', len(EXCLUDE_INTL), '| dom_custom', 1, '| dom_exclude', len(EXCLUDE_DOM))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 日报 override 构建（合刊：12-06 休刊 → 覆盖 12-06/12-07）

规则要点：
- 国际 ≥88 全纳入；综合条 S1/S2 吸收 6 条同事件多源
- 低分补充走 intl_include（87/86/85/84 共 9 条）
- 国内 ≥80 纳入 9 条；zaobao 2 条剔除，孟庆丰改人民网权威源（dom_custom）
- 经贸动向补充 2 条央视原创（dom_custom）
"""
import json, os, shutil, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = '2026-12-07'
OV = os.path.join(BASE, 'data', 'brief-override.json')

nd = json.load(open(os.path.join(BASE, 'data', 'news-data.json')))
intl_items = nd['archive'][TODAY]
cd = json.load(open(os.path.join(BASE, 'data', 'china-news.json')))
dom_items = cd['archive'][TODAY]


def find(items, frag, label=''):
    hits = [a for a in items if frag in (a.get('url') or '')]
    assert len(hits) == 1, f'URL 片段命中 {len(hits)} 条（应为 1）：{frag} {label}'
    return hits[0]


# ---------------- 国际：综合条 ----------------
S1_URLS = [
    find(intl_items, 'scmp.com/news/china/military/article/3377024')['url'],
    find(intl_items, 'nytimes.com/2026/12/05/us/politics/china-tested-space-based-weapon')['url'],
]
S2_URLS = [
    find(intl_items, 'bloomberg.com/news/articles/2026-12-06/doj-s-blanche')['url'],
    find(intl_items, 'bloomberg.com/news/articles/2026-12-06/nvidia-s-huang-to-confront')['url'],
    find(intl_items, 'reuters.com/world/us/us-lawmakers-question-lutnicks')['url'],
    find(intl_items, 'nytimes.com/2026/12/06/world/asia/nvidia-congress')['url'],
]

S1_SUM = (
    '中国天基武器试验自路透社 12 月 4 日独家披露后持续发酵。路透引述四名知情人士称，中方今年 10 月下旬在距地面约 200 公里的'
    '近地轨道上，由卫星发射弹体尝试拦截一枚自地面发射的导弹；五角大楼一名官员随后向《纽约时报》证实美方知悉此事，纽时 12 月 5 日'
    '报道将其定性为北京正在构建威胁美国国家安全利益的能力，并联系美国“金穹”天基拦截计划讨论太空军事化走向。12 月 6 日，'
    '美军印太司令部司令塞缪尔·帕帕罗在加利福尼亚州西米谷里根国防论坛上首次公开表态，称对中国“从太空使用武器”的“胆大妄为”'
    '感到意外，指中方试图“掩盖”此次行动，并称中国不断增长的空间战能力构成华盛顿必须应对的新军事挑战。中国国防部与驻美使馆'
    '此前未回应置评。（综合南华早报、纽约时报）'
)

S2_SUM = (
    '英伟达芯片流向争议在 12 月 6 日出现行政与立法两个方向的并行进展。行政一侧，美国司法部长托德·布兰奇明确表示，司法部没有'
    '证据表明英伟达或其首席执行官黄仁勋实施了犯罪，并称美方对英伟达展开调查“是因为他们是谁”，被外界解读为调查动因更多来自'
    '企业在 AI 芯片领域的垄断性地位与对华销售争议，而非具体违法事实。立法一侧的追问并未停止：彭博社报道黄仁勋自争议爆发以来'
    '一直试图控制危机，但随着丑闻发酵将面对更多国会质询；路透社报道国会议员转而质疑商务部长卢特尼克的监管责任，追问工业与'
    '安全局在出口许可审批与最终用途核查上是否存在失职，使问责焦点从企业延伸到出口管制执行链条。《纽约时报》则从案件中涉及'
    '的中国籍人士配合调查问题切入，讨论跨境司法协助与个人义务的边界。上述进展均发生在黄仁勋 12 月 1 日出席众议院外交事务'
    '委员会闭门作证、众院随后公布 253 页笔录之后。（综合彭博社、路透社、纽约时报）'
)

intl_custom = [
    {
        'title': '综合：中国天基武器试验引美方连环表态，太平洋司令帕帕罗称「胆大妄为」',
        'title_en': "China's space-based weapon test draws US pushback as Pacific commander calls it 'brazen'",
        'category': '中美博弈',
        'source': '综合',
        'priority_score': 1000,
        'urls': S1_URLS,
        'items': [
            {'media': '南华早报 · 军方首度公开回应',
             'title': '美太平洋司令帕帕罗称中国卫星武器试验“胆大妄为”，首度公开回应天基拦截'},
            {'media': '纽约时报 · 美方官员确认',
             'title': '纽时：美国官员称中国试射太空武器，太空军备竞赛叙事升温'},
        ],
        'summary': S1_SUM,
    },
    {
        'title': '综合：美司法部长称英伟达与黄仁勋「无犯罪证据」，国会转追商务部监管责任',
        'title_en': 'US attorney general says no evidence Nvidia or Huang committed crimes as Congress turns to Commerce oversight',
        'category': '中美博弈',
        'source': '综合',
        'priority_score': 1000,
        'urls': S2_URLS,
        'items': [
            {'media': '彭博社 · 司法部定调',
             'title': '司法部长布兰奇：无证据显示黄仁勋或英伟达犯罪，调查“只因他们是谁”'},
            {'media': '彭博社 · 国会追问',
             'title': '彭博社：黄仁勋丑闻加深，将面对更多国会质询'},
            {'media': '路透社 · 商务部问责',
             'title': '美议员质疑卢特尼克监管失职，英伟达丑闻牵出商务部内部问责'},
            {'media': '纽约时报 · 解释性报道',
             'title': '纽时：英伟达芯片案延伸追问——中国公民是否须向党“全部交代”'},
        ],
        'summary': S2_SUM,
    },
]

# ---------------- 国际：低分补充纳入 ----------------
INCLUDE_FRAGS = [
    'reuters.com/world/asia-pacific/china-coast-guard-expels-japanese-fishing-boat',   # 87 钓鱼岛
    'reuters.com/world/asia-pacific/north-korea-says-china-summit',                    # 87 中朝
    'ft.com/content/6ddd820f',                                                         # 87 德国工会
    'scmp.com/news/china/military/article/3377033',                                    # 86 珠海航展
    'scmp.com/news/china/diplomacy/article/3377012',                                   # 86 斐济
    'bloomberg.com/news/articles/2026-12-06/china-police-find-ai-data-issues',         # 86 AI 数据
    'reuters.com/world/us/us-senate-democratic-leader-chuck-schumer',                  # 85 舒默
    'scmp.com/news/china/diplomacy/article/3377006',                                   # 84 傅聪
]
intl_include = [find(intl_items, f)['url'] for f in INCLUDE_FRAGS]

# ---------------- 国际：剔除（含综合条原 URL） ----------------
EXCLUDE_FRAGS = [
    'scmp.com/news/hong-kong/law-and-crime/article/3377038',      # 香港13国声明（涉华负面指控，本期不收）
    'ft.com/content/cfb56b85',                                     # 英国拒绝监管前沿AI（偏离关注面）
    'theguardian.com/world/2026/dec/06/putin-unlikely',            # CIA 普京（俄乌，低优先）
    'theguardian.com/world/2026/dec/06/gadi-eisenkot',             # 以色列总理（低优先）
    'aljazeera.com/economy/2026/12/6/trump-calls-for-giant-rate-cut',   # 特朗普施压降息
    'bbc.com/news/articles/india-chipmaking-ambitions',            # 印度芯片（低优先）
    'theguardian.com/world/2026/dec/06/tories-eu-european',        # ECHR
    'aljazeera.com/news/2026/12/6/qatars-pm',                      # 卡塔尔
    'whitehouse.gov/releases/2026/12/ambassador-waltz',            # 白宫周日节目
    'reuters.com/world/us/us-defense-chief-presses-massive-pentagon-spending',  # 85 军费（=12-05 期国防预算条同事件）
]
intl_exclude_urls = [find(intl_items, f)['url'] for f in EXCLUDE_FRAGS] + S1_URLS + S2_URLS

# 校验：纳入 + 剔除 + 综合 = 全量
covered = set(intl_include) | set(intl_exclude_urls)
singles_88 = [a['url'] for a in intl_items
              if int(a.get('priority_score') or 0) >= 88
              and a['url'] not in covered]
all_urls = {a['url'] for a in intl_items}
assert len(covered) + len(singles_88) == len(all_urls), (
    f'覆盖校验失败：covered {len(covered)} + singles88 {len(singles_88)} != {len(all_urls)}')

# ---------------- 国内：剔除 zaobao ----------------
DOM_EXCLUDE_FRAGS = [
    'zaobao.com/news/china/story20261206-10113097',   # 孟庆丰（改人民网权威源）
    'zaobao.com/news/china/story20261206-10112617',   # 两地大火被约谈（与央视 07 同事件）
]
dom_exclude_urls = [find(dom_items, f)['url'] for f in DOM_EXCLUDE_FRAGS]

dom_custom = [
    {
        'title': '公安部原党委委员、副部长孟庆丰接受审查调查，曾参与“猎狐”境外追逃',
        'category': '人事任免',
        'source': '人民网/新华社',
        # https 端口在本机不可达（curl 000），http 可达且正文逐字核验一致
        'urls': ['http://society.people.com.cn/n1/2026/1206/c1008-40846553.html'],
        'summary': (
            '据中央纪委国家监委网站 12 月 6 日通报，公安部原党委委员、副部长孟庆丰涉嫌严重违纪违法，目前正接受中央纪委国家监委'
            '纪律审查和监察调查，新华社同日播发该消息，人民网 12 月 6 日 16 时 14 分转载。据公开报道，孟庆丰退休已逾六年半，'
            '任内曾负责“猎狐”境外追逃追赃专项行动。此次通报是近期公安系统又一名被查的原副部级领导干部。'
        ),
    },
    {
        'title': '“海马”号完成第 1000 潜次作业，作业能力提升至 6000 米级',
        'category': '经贸动向',
        'source': '央视新闻',
        'urls': ['https://news.cctv.com/2026/12/06/ARTISy0qJXmRM43LxtjqhmrJ261206.shtml'],
        'summary': (
            '自然资源部 12 月 5 日发布消息，我国自主研制的首台 4500 米级深海遥控潜水器“海马”号近日在南海完成第 1000 潜次作业'
            '任务，执行任务的“海洋地质二号”科考船已返回广州南沙科考码头。该装备 2008 年立项、国产化率目标 90%，2014 年下潜至'
            '4502 米通过海试验收，2015 年正式投用，年均下潜近百次。团队带头人、中国地质调查局广州海洋局正高级工程师陈宗恒介绍，'
            '“海马”号目前作业能力已提升至 6000 米级，整体性能达世界先进水平，具备 10 吨级独立打捞能力，可在海底完成结壳取样、'
            '海底钻探等精细作业，其家族已从 1 台发展到 3 台。'
        ),
    },
    {
        'title': '东北全面振兴十年累计进出口近 12 万亿元',
        'category': '经贸动向',
        'source': '央视新闻',
        'urls': ['https://news.cctv.com/2026/12/07/ARTICuQWTjZhI4mht0ThdZ6d261207.shtml'],
        'summary': (
            '央视 12 月 7 日报道，沈阳海关数据显示，东北全面振兴建设十年来累计进出口近 12 万亿元，呈现增长平稳、结构趋好、'
            '动能向新的发展态势。报道称，加快东北老工业基地全面振兴是完善我国对外开放战略布局的重要部署，全面深化改革、'
            '扩大开放是振兴东北老工业基地的治本之策。'
        ),
    },
]

override = {
    'date': TODAY,
    'skip_diplo': True,
    'coverage_note': '本期为 12 月 6 日至 7 日合刊（12 月 6 日休刊）',
    'intl_include': intl_include,
    'intl_exclude_urls': intl_exclude_urls,
    'intl_custom': intl_custom,
    'dom_exclude_urls': dom_exclude_urls,
    'dom_custom': dom_custom,
}

if os.path.exists(OV):
    shutil.copy(OV, OV + '.bak-20261205')

json.dump(override, open(OV, 'w'), ensure_ascii=False, indent=1)

# 回读校验
back = json.load(open(OV))
assert back['date'] == TODAY and back['skip_diplo'] is True
print('✅ override 已写入并通过 json.load 回读')
print('  intl_include', len(back['intl_include']))
print('  intl_exclude_urls', len(back['intl_exclude_urls']))
print('  intl_custom', len(back['intl_custom']), '（urls 合计', sum(len(c['urls']) for c in back['intl_custom']), '）')
print('  dom_exclude_urls', len(back['dom_exclude_urls']))
print('  dom_custom', len(back['dom_custom']))
print('  国际单条（≥88 未被综合/剔除吸收）', len(singles_88))
print('  预计国际卡片 =', len(singles_88) + len(back['intl_custom']))

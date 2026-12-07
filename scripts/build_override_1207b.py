#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-07 终版 override 构建（10:27 补发终版：看板定稿后重编）

背景：09:30 首发版生成时国际看板仍在写入（31 条），国内看板尚未完成质量后处理（24 条含栏目体/软稿）。
     10:27 看板已定稿（国际 53 条 / 国内 13 条），故按定稿数据重编终版。
"""
import json, os, shutil, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTL = os.path.join(BASE, 'data', 'news-data.json')
OVR = os.path.join(BASE, 'data', 'brief-override.json')

nd = json.load(open(INTL))
arr = nd['archive']['2026-12-07']


def pick(frag):
    hits = [a for a in arr if frag in a.get('url', '')]
    assert len(hits) == 1, f'{frag} 命中 {len(hits)} 条'
    return hits[0]


U = {
    'paparo':      'https://www.scmp.com/news/china/military/article/3377024/chinas-brazen-satellite-weapon-test-poses-challenge-us-pacific-commander-paparo',
    'nyt_space':   'https://www.nytimes.com/2026/12/05/us/politics/china-tested-space-based-weapon.html',
    'ratcliffe':   'https://www.nytimes.com/2026/12/05/us/politics/ratcliffe-alice-huang-cia-nvidia.html',
    'blanche':     'https://www.bloomberg.com/news/articles/2026-12-06/doj-s-blanche-says-no-evidence-huang-nvidia-committed-crimes',
    'huang_more':  'https://www.bloomberg.com/news/articles/2026-12-06/nvidia-s-huang-to-confront-more-questions-as-scandal-deepens',
    'reuters_law': 'https://www.reuters.com/legal/government/us-lawmakers-question-lutnicks-oversight-amid-nvidia-scandal-2026-12-06',
    'bbc':         'https://www.bbc.co.uk/news/articles/cmlywz07290po',
    'nyt_citizen': 'https://www.nytimes.com/2026/12/06/world/asia/nvidia-congress-communist-party-china.html',
    'bbg_tw':      'https://www.bloomberg.com/news/articles/2026-12-07/taiwan-stocks-tumble-5-as-nvidia-reviews-chip-shipments',
    'reuters_tw':  'https://finwire.io/news/stock-markets-news/taiwan-working-with-us-to-investigate-transshipment-of-ai-servers-to-china',
    'taipei':      'https://www.taipeitimes.com/News/front/archives/2026/12/06/2003868960',
    'bi':          'https://www.bloomberg.com/news/articles/2026-12-06/china-ai-gap-with-us-likely-to-widen-on-new-chip-curbs-bi-says',
    'df17':        'https://www.scmp.com/news/china/military/article/3377027/chinas-upgraded-df-17-missiles-could-reduce-us-bases-japan-ashes-report-says',
    'tungsten':    'https://www.scmp.com/news/china/science/article/3376838/huge-new-tungsten-belt-could-double-chinas-reserves-vital-ai-chips-and-weapons',
    'moore':       'https://www.bloomberg.com/news/articles/2026-12-06/china-s-moore-threads-delivers-20-000-gpus-for-ai-cluster',
    'loans':       'https://www.reuters.com/technology/banks-tighten-scrutiny-asian-data-centre-loans-after-us-chip-rules-2026-12-06',
    'ft_ed':       'https://www.ft.com/content/fc3f06dc-8c0b-472b-af3a-88be949a088c',
    'ai_data':     'https://www.bloomberg.com/news/articles/2026-12-06/china-police-find-ai-data-issues-at-over-60-of-firms-inspected',
    'sipri':       'https://www.straitstimes.com/asia/revenue-at-china-military-firms-turns-the-corner-after-corruption-crackdown',
    'ft_union':    'https://www.ft.com/content/6ddd820f-3be2-463c-a0eb-6cd8c5ed07c9',
    'fiji':        'https://www.scmp.com/news/china/diplomacy/article/3377012/china-hands-over-military-facility-fiji-after-australia-defence-pact-takes-effect',
    'water':       'https://www.reuters.com/world/asia-pacific/china-fires-water-cannon-philippine-vessel-south-china-sea-2026-12-06',
    'trimaran':    'https://www.scmp.com/news/china/military/article/3376969/chinas-interest-trimaran-warships-deepens-satellite-spots-new-vessel',
    'zhuhai':      'https://www.scmp.com/news/china/military/article/3377033/china-unveils-drone-terminator-machine-shotgun-eve-zhuhai-air-show',
    'nk':          'https://www.reuters.com/world/asia-pacific/north-korea-says-china-summit-concludes-most-significant-year-bilateral-ties-2026-12-06',
    # 排除项
    'xinhua13':    'https://english.news.cn/20261206/4854fc21b4a0471cbfa15439edafe62e/c.html',
    'thepaper':    'https://www.thepaper.cn/newsDetail_forward_34640471',
}
# 逐条确认 URL 存在（防止手抄偏差）
for k, u in U.items():
    assert any(a.get('url') == u for a in arr), f'{k} URL 未命中: {u}'

# 所有 >=88 条目必须被「收录」或「显式排除」之一覆盖
used = {U[k] for k in U if k not in ('xinhua13', 'thepaper')}
excluded = {U['xinhua13'], U['thepaper']}
pool88 = {a['url'] for a in arr if int(a.get('priority_score') or 0) >= 88}
missing = pool88 - used - excluded
assert not missing, f'>=88 有未处理条目: {missing}'
print('>=88 池 %d 条：收录 %d + 显式排除 %d = %d' % (
    len(pool88), len(pool88 & used), len(pool88 & excluded), len(pool88 & used) + len(pool88 & excluded)))

intl_custom = [
    {
        'title': '综合：中国天基武器试验引美方连环表态，太平洋司令帕帕罗称「胆大妄为」',
        'title_en': "China's space-based weapon test draws US pushback as Pacific commander calls it 'brazen'",
        'category': '中美博弈',
        'source': '综合',
        'priority_score': 1000,
        'urls': [U['paparo'], U['nyt_space']],
        'items': [
            {'media': '南华早报 · 军方首度公开回应',
             'title': '美太平洋司令帕帕罗称中国卫星武器试验“胆大妄为”，首度公开回应天基拦截'},
            {'media': '纽约时报 · 美方官员确认',
             'title': '纽时：美国官员称中国试射太空武器，太空军备竞赛叙事升温'},
        ],
        'summary': '中国天基武器试验自路透社 12 月 4 日独家披露后持续发酵。路透引述四名知情人士称，中方今年 10 月下旬在距地面约 200 公里的近地轨道上，由卫星发射弹体尝试拦截一枚自地面发射的导弹；五角大楼一名官员随后向《纽约时报》证实美方知悉此事，纽时 12 月 5 日报道将其定性为北京正在构建威胁美国国家安全利益的能力，并联系美国“金穹”天基拦截计划讨论太空军事化走向。12 月 6 日，美军印太司令部司令塞缪尔·帕帕罗在加利福尼亚州西米谷里根国防论坛上首次公开表态，称对中国“从太空使用武器”的“胆大妄为”感到意外，指中方试图“掩盖”此次行动，并称中国不断增长的空间战能力构成华盛顿必须应对的新军事挑战。中国国防部与驻美使馆此前未回应置评。（综合南华早报、纽约时报）',
    },
    {
        'title': '综合：英伟达调查行政立法两线并行——司法部称无犯罪证据，国会转追商务部监管责任',
        'title_en': 'US attorney general says no evidence Nvidia or Huang committed crimes as Congress turns to Commerce oversight',
        'category': '中美博弈',
        'source': '综合',
        'priority_score': 1000,
        'urls': [U['blanche'], U['huang_more'], U['reuters_law'], U['bbc'], U['nyt_citizen']],
        'items': [
            {'media': '彭博社 · 司法部定调',
             'title': '司法部长布兰奇：无证据显示黄仁勋或英伟达犯罪，调查“只因他们是谁”'},
            {'media': '彭博社 · 国会追问',
             'title': '彭博社：黄仁勋丑闻加深，将面对更多国会质询'},
            {'media': '路透社 · 商务部问责',
             'title': '美两党议员质疑卢特尼克出口管制监管失职，或推动移交商务部权限'},
            {'media': '英国广播公司 · 趋势判断',
             'title': 'BBC：参院质询只是预演，大型科技公司面临更严国会审查'},
            {'media': '纽约时报 · 解释性报道',
             'title': '纽时：英伟达芯片案延伸追问——中国公民是否须向党“全部交代”'},
        ],
        'summary': '英伟达芯片流向争议在 12 月 6 日呈现行政与立法两个方向的并行进展。行政一侧，美国司法部长托德·布兰奇明确表示，司法部没有证据表明英伟达或其首席执行官黄仁勋实施了犯罪，并称美方对英伟达展开调查“是因为他们是谁”，被外界解读为调查动因更多来自企业在 AI 芯片领域的垄断性地位与对华销售争议，而非具体违法事实。立法一侧的追问并未停止：彭博社报道黄仁勋自争议爆发以来一直试图控制危机，但随着丑闻发酵将面对更多国会质询；路透社报道两党议员转而质疑商务部长卢特尼克的监管责任，追问工业与安全局在出口许可审批与最终用途核查上是否存在失职，甚至提出将部分权限移交其他部门，使问责焦点从企业延伸到出口管制执行链条。BBC 同日分析认为，黄仁勋在参议院银行委员会的公开听证只是预演，议员们对其关于芯片如何流入中国、与黄乐（Alice Huang）关系的回答并不满意，跨党派不满正在升温，12 月 10 日他还将出席众议院情报委员会机密听证。《纽约时报》则从案件中涉及的中国籍人士配合调查问题切入，讨论跨境司法协助与个人义务的边界。（综合彭博社、路透社、英国广播公司、纽约时报）',
    },
    {
        'title': '综合：英伟达重评台湾受控产品出货，台股单日暴跌 5% 失守 4 万点，台湾方面与美方启动联合调查',
        'title_en': 'Nvidia re-evaluates Taiwan shipments as Taipei stocks tumble and Taiwan joins US transshipment probe',
        'category': '中美博弈',
        'source': '综合',
        'priority_score': 1000,
        'urls': [U['bbg_tw'], U['reuters_tw'], U['taipei']],
        'items': [
            {'media': '彭博社 · 市场冲击',
             'title': '英伟达重评台湾受控产品出货，台股开盘暴跌逾 2000 点失守 4 万点'},
            {'media': '路透社 · 台湾方面与美方联合调查',
             'title': '台湾地区经济主管部门证实正与美方联合调查 AI 服务器经第三地转运中国'},
            {'media': '台北时报 · 出货链溯源',
             'title': '《台北时报》：英伟达合规审查指向台湾出货，对台营收占其总销售逾四分之一'},
        ],
        'summary': '英伟达在向美国证券交易委员会递交的延迟申报文件中称，正重新评估在台湾的部分受控产品出货是否符合美国法规及其会计影响，这一披露在 12 月 7 日直接冲击台北股市：加权指数早盘最低 38905.65 点、下跌 2057.81 点，重挫 5%，失守 4 万点整数关口与月线支撑，台积电早盘最低 2165 元新台币、跌幅逾 4%，台达电与日月光投控跌逾 6%，联电、南亚科跌逾 7%；台湾地区服务器厂商目前仅针对美国新纳入管制的泰国、新加坡、马来西亚、印尼及巴西五国暂停受控产品出货，华硕、仁宝 6 日均发布重大讯息否认被要求暂停出货。台湾地区经济主管部门 12 月 6 日深夜证实，正与美国主管部门合作调查高端 AI 服务器经第三国非法转运至中国大陆的情况，称已有多起案件进入司法调查程序，并重申正研议扩大出口管制范围、年内已举办 18 场宣导会；此前 8 月台湾地区检方已起诉 9 人，包括英伟达与超微（Super Micro）员工。《台北时报》12 月 6 日头条则追溯出货链：两家中国企业将英伟达 Blackwell 芯片安装在上海一座与黄乐（Alice Huang）关联的数据中心，其中一台 GB300 NVL72 整柜经序列号追溯至技嘉科技，技嘉称该机柜 2025 年底凭台湾地区出口许可发往一名马来西亚客户；报道并披露英伟达截至 10 月 25 日止三个月来自总部设在台湾的客户营收达 303 亿美元，占其总销售 1158 亿美元的四分之一以上。（综合彭博社、路透社、台北时报）',
    },
]

override = {
    'date': '2026-12-07',
    'skip_diplo': True,
    'coverage_note': '本期为 12 月 6 日至 7 日合刊（12 月 6 日休刊）· 本版为当日终版，按看板定稿数据重编',
    'intl_include': [U['ft_union'], U['fiji'], U['zhuhai'], U['nk'], U['ai_data']],
    'intl_exclude_urls': [
        U['paparo'], U['nyt_space'],
        U['blanche'], U['huang_more'], U['reuters_law'], U['bbc'], U['nyt_citizen'],
        U['bbg_tw'], U['reuters_tw'], U['taipei'],
        U['xinhua13'], U['thepaper'],
    ],
    'intl_custom': intl_custom,
    'dom_exclude_urls': [],
    'dom_custom': [],
}

shutil.copy(OVR, OVR + '.bak-1207-first-edition')
json.dump(override, open(OVR, 'w'), ensure_ascii=False, indent=1)
back = json.load(open(OVR))
assert back['date'] == '2026-12-07' and len(back['intl_custom']) == 3
print('override 写入 OK：include %d / exclude %d / intl_custom %d' % (
    len(back['intl_include']), len(back['intl_exclude_urls']), len(back['intl_custom'])))

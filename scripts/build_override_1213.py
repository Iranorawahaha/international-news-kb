#!/usr/bin/env python3
"""构建 2026-12-13 日报 override（合刊 12-12 + 12-13）。
URL 片段唯一命中 + 断言 + json.load 回读校验。"""
import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTL = json.load(open(os.path.join(BASE, 'data', 'news-data.json')))['archive']['2026-12-12']
DOM = json.load(open(os.path.join(BASE, 'data', 'china-news.json')))['archive']['2026-12-13']
OUT = os.path.join(BASE, 'data', 'brief-override.json')

def pick(rows, frag):
    hit = [a for a in rows if frag in a.get('url', '')]
    assert len(hit) == 1, f'片段 {frag!r} 命中 {len(hit)} 条，应为 1'
    return hit[0]['url']

# ---- 综合 S1：习特会前瞻五侧面 ----
s1 = [pick(INTL, f) for f in ['3377716', '3377807', '3377669', '3377808', '3377753']]
# ---- 综合 S2：会前善意互动 ----
s2 = [pick(INTL, f) for f in ['china-arrests-26-people', 'china-resumes-us-sorghum', '3377665']]

# 单条保留
u_02 = pick(INTL, 'china-warns-of-countermeasures')
u_04 = pick(INTL, 'huawei-says-ascend')
u_07 = pick(INTL, '3377828')

# 低分补充（平衡板块）
inc = [pick(INTL, f) for f in ['3377832', '3377694', '3377745', 'trump-signs-memo',
                               '3377846', '3377701', '3377705']]

ov = {
    'date': '2026-12-13',
    'skip_diplo': True,
    'coverage_note': '本期为周末合刊，覆盖 12 月 12 日（周六）至 13 日（周日）资讯',
    # 进综合的原条目全部排除（含 S1/S2 的 8 条）
    'intl_exclude_urls': s1 + s2,
    'intl_include': inc,
    'intl_custom': [
        {
            'title': '综合：习特会前瞻五侧面——习近平赴迈阿密G20阐述经济立场，关税、民意与多边博弈交织',
            'title_en': 'Five sides of the Xi-Trump summit preview: Xi to outline economic stance at Miami G20 as tariffs, public opinion and multilateral jostling converge',
            'category': '中美博弈',
            'source': '综合',
            'priority_score': 1000,
            'summary': '下周迈阿密G20峰会与今年第四次习特会临近，中美关系呈现多重侧面交织。行程安排上，中国外交部宣布习近平将于12月13日至16日赴美出席峰会并与特朗普会晤，特朗普称预计两国将延长明年1月到期的贸易休战、中方将增购大豆等产品，习近平将在会上阐述中国经济增长立场。经贸领域，美国贸易代表格里尔在《金融时报》撰文指责中国是「全球结构性产能过剩最大贡献者」，为会晤增添博弈色彩。关系展望上，美中关系全国委员会旗下布什基金会总裁费尔斯坦警告，两国国内政治变化正威胁打破一年多来的相对稳定，进入「未知水域」。民意层面，最新民调显示美国选民倾向以较不对抗方式对华接触，不愿因台湾问题开战。多边环境方面，分析人士认为在G20联合盟友对抗北京的尝试可能损害双边谈判，中美或优先维持稳定，欧盟或成变数。（南华早报）',
            'urls': s1,
            'items': [
                {'media': '南华早报 · 行程立场', 'title': '习近平确认赴迈阿密G20，将与特朗普举行今年第四次会晤并阐述经济立场'},
                {'media': '南华早报 · 关税博弈', 'title': '美贸易代表格里尔指责中国「扭曲全球贸易」，称产能过剩最大推手'},
                {'media': '南华早报 · 关系展望', 'title': '美改善关系基金会警告政治动态或冲击一年稳定局面'},
                {'media': '南华早报 · 民意走向', 'title': '民调：美国选民希望接触北京而非因台湾开战，对华态度转暖'},
                {'media': '南华早报 · 多边环境', 'title': '分析：美主导「对华贸易机器」打压在G20难成行，欧盟或成变数'},
            ],
        },
        {
            'title': '综合：习特会前善意信号交织——中国打击芬太尼贸易、增购美高粱，特朗普致电加快签证',
            'title_en': 'Goodwill gestures before Xi-Trump summit: China cracks down on fentanyl trade, resumes US sorghum buys, Trump fast-tracks visas',
            'category': '中美博弈',
            'source': '综合',
            'priority_score': 1000,
            'summary': '习特会前夕，中美双方密集释放缓和与善意信号。执法合作方面，据新华社援引公安部消息，中国在四起涉敏感化学品非法贸易案件中逮捕26名嫌疑人，其中一起涉及宣传销售芬太尼前体的公司，回应美方长期要求。经贸善意方面，中国本周订购美国高粱船货，打破数月采购停滞，呼应特朗普所称中方将增购大豆等农产品的表态，农产品采购是贸易休战协议核心内容。礼宾安排方面，特朗普表示已就纽约中国厨师梁杰才遇害一事与习近平通电话，并加快为其亲属赴美参加葬礼办理旅行许可，此举同样安排在两国领导人迈阿密会晤前夕。（彭博社／南华早报）',
            'urls': s2,
            'items': [
                {'media': '彭博社 · 执法合作', 'title': '习近平访美前中国披露芬太尼相关打击行动，公安部逮捕26人'},
                {'media': '彭博社 · 经贸善意', 'title': '习特会前中国恢复采购美国高粱，打破数月停滞'},
                {'media': '南华早报 · 礼宾善意', 'title': '特朗普致电习近平，加快为遇害中国厨师家属办理签证'},
            ],
        },
    ],
    'dom_exclude_urls': [],
}

json.dump(ov, open(OUT, 'w'), ensure_ascii=False, indent=2)
chk = json.load(open(OUT))
assert chk['date'] == '2026-12-13' and chk['skip_diplo'] is True
assert len(chk['intl_custom'][0]['urls']) == 5 and len(chk['intl_custom'][0]['items']) == 5
assert len(chk['intl_custom'][1]['urls']) == 3 and len(chk['intl_custom'][1]['items']) == 3
assert len(chk['intl_exclude_urls']) == 8 and len(chk['intl_include']) == 7
print('OK 写出并回读校验通过')
print('S1:', s1)
print('S2:', s2)
print('单条保留:', u_02, u_04, u_07)
print('include:', inc)

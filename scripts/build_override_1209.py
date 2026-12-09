#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 期日报 override 构建（URL 精确命中 + assert + json.load 回读）"""
import json, os, shutil, sys

BASE = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50'
TODAY = '2026-12-09'

nd = json.load(open(f'{BASE}/data/news-data.json'))
cd = json.load(open(f'{BASE}/data/china-news.json'))
I = nd['archive'][TODAY]
D = cd['archive'][TODAY]

def norm(u):
    return (u or '').strip().rstrip('/').lower()

imap = {}
for a in I:
    imap.setdefault(norm(a.get('url')), a)
dmap = {}
for a in D:
    dmap.setdefault(norm(a.get('url')), a)

def pick_intl(frag, min_score=None):
    hits = [a for a in I if frag.lower() in (a.get('url') or '').lower()]
    assert len(hits) == 1, f'intl frag {frag} hits={len(hits)}'
    a = hits[0]
    if min_score is not None:
        assert (a.get('priority_score') or 0) >= min_score, (frag, a.get('priority_score'))
    return a

def pick_dom(frag, min_score=None):
    hits = [a for a in D if frag.lower() in (a.get('url') or '').lower()]
    assert len(hits) == 1, f'dom frag {frag} hits={len(hits)}'
    a = hits[0]
    if min_score is not None:
        assert (a.get('priority_score') or 0) >= min_score, (frag, a.get('priority_score'))
    return a

U = {
    'nyt_mega': 'https://www.nytimes.com/2026/12/08/us/politics/megaspeed-nvidia-ai-chips-servers-china.html',
    'nyt_mss': 'https://www.nytimes.com/2026/12/08/us/politics/nvidia-megaspeed-huang-china-mss.html',
    'bbc_teter': 'https://www.bbc.co.uk/news/articles/cqpv9xw7dg8zo',
    'bbg_doj': 'https://www.bloomberg.com/news/articles/2026-12-09/doj-case-increases-focus-on-what-nvidia-knew-about-beautiful-boss',
    'ft_nsa': 'https://www.ft.com/content/fee70276-92d9-4a2d-a028-aa1a07c632df',
    'bbc_ms': 'https://www.bbc.co.uk/news/articles/c5vg2zxnz743o',
    'bbc_anth': 'https://www.bbc.co.uk/news/articles/cmg46px4gee7o',
    'gd_anth': 'https://www.theguardian.com/technology/2026/dec/08/anthropic-claude-ai-encryption',
}
# 断言：合并进综合的条目必须在看板中真实存在
for k, u in U.items():
    if k in ('bbc_anth', 'gd_anth'):
        continue  # 这两条为补充源，不在看板今日组
    assert norm(u) in imap, f'not in board today: {k}'

# ============ 国际：合并为 2 条综合，原条目全部排除 ============
merged_intl = [U['nyt_mega'], U['nyt_mss'], U['bbc_teter'], U['bbg_doj'],
               U['ft_nsa'], U['bbc_ms']]

intl_custom = [
    {
        'title': '综合：美司法部起诉麦格士佩相关高管，英伟达芯片走私案进入刑事程序',
        'title_en': 'US indicts Megaspeed-linked executive in US$2.5bn Nvidia chip-smuggling case',
        'category': '中美博弈',
        'source': '综合',
        'priority_score': 1000,
        'summary': ('美国司法部 12 月 8 日解封更新起诉书，指控一名中国籍科技高管代表新加坡麦格士佩（Megaspeed）公司，'
                    '串通一名华裔美国人和一名台湾商人，将搭载英伟达高端芯片的服务器经第三地转运至中国，涉案金额约 25 亿美元，'
                    '这是黄仁勋承认存在芯片走私后美方公布的首批刑事指控。同日《纽约时报》援引美方情报称，麦格士佩内部不止黄乐一人'
                    '与中国国家安全部有过接触，关系深于此前公开认知。英伟达总法律顾问蒂姆·泰特在国会闭门听证中承认，公司收购一家'
                    '以色列企业时与中方存在“非公开”约定，国会已于 12 月 7 日公开证词记录。彭博社指出，新起诉书把焦点转向公司高层'
                    '对走私行为的知情程度——高端芯片是否就在管理层眼皮底下流向中国，成为后续听证与立法推进的核心争点。'
                    '（纽约时报/BBC/彭博社/南华早报）'),
        'urls': [U['nyt_mega'], U['nyt_mss'], U['bbc_teter'], U['bbg_doj']],
        'items': [
            {'media': '纽约时报', 'title': '美司法部起诉涉 Megaspeed 中国籍高管，指控走私 25 亿美元英伟达芯片'},
            {'media': '纽约时报', 'title': '纽时：Megaspeed 多名员工与中国国安部接触，关系深于已知'},
            {'media': 'BBC', 'title': '英伟达总法律顾问国会作证：收购以色列公司时与中方有非公开协议'},
            {'media': '彭博社', 'title': '彭博：司法部新起诉书把焦点转向英伟达高层知情程度'},
        ],
    },
    {
        'title': '综合：美方就 AI 安全密集发声，NSA 称外国行为体正瞄准美国 AI 企业',
        'title_en': 'NSA says foreign actors target US AI companies as Anthropic tightens model access',
        'category': 'AI·科技',
        'source': '综合',
        'priority_score': 1000,
        'summary': ('美国人工智能安全议题在 12 月 8 日至 9 日集中升温。美国国家安全局表示，外国行为体正“积极瞄准”美国主要'
                    '人工智能企业，试图获取模型权重、训练数据与关键算法，手段包括针对研究人员的社会工程、供应链渗透与云环境入侵。'
                    'Anthropic 同日宣布禁止用户使用其聊天机器人 Claude 从事破解互联网安全通信与交易加密的研究，相关条款已写入'
                    '使用政策；有报道称美国国家安全局正在考虑限制“AI 辅助密码学研究”。微软总裁布拉德·史密斯警告，世界不应等到'
                    '“真正灾难性的事件”发生才采取行动，呼吁建立类似航空业的安全事故报告机制、并要求前沿模型开发者承担责任。'
                    '三方表态指向同一判断：AI 能力的扩散速度快于防护体系的建设速度。（金融时报/BBC/卫报）'),
        'urls': [U['ft_nsa'], U['bbc_anth'], U['gd_anth'], U['bbc_ms']],
        'items': [
            {'media': '金融时报', 'title': '美国家安全局称外国行为体正“积极瞄准”美国主要 AI 企业'},
            {'media': 'BBC', 'title': 'Anthropic 收紧新模型开放范围，网络安全界警告 AI 攻击风险上升'},
            {'media': '卫报', 'title': 'Anthropic 禁止用 Claude 破解加密系统，美国家安全局酝酿限制'},
            {'media': 'BBC', 'title': '微软警告：AI 安全问题上世界“时间已经不多”'},
        ],
    },
]

# 低分但本期必收（<88）
intl_include = [
    pick_intl('chinas-hygon-unveil-new-gpu', 86)['url'],
    pick_intl('china-reveals-cloud-shadow-strike-drones', 85)['url'],
]

# ============ 国内：文联「报道+全文」合并 ============
d_report = pick_dom('VIDEo72pbGpJw7Z45VSKbqhV261208')
d_speech = pick_dom('content_7088144')
dom_custom = [{
    'title': '习近平出席中国文联十二大、中国作协十一大开幕式并讲话',
    'category': '元首动态',
    'source': '综合',
    'summary': ('中国文联第十二次全国代表大会、中国作协第十一次全国代表大会 12 月 8 日在京开幕，习近平出席开幕式并讲话，'
                '李强、赵乐际等出席。讲话回顾五年来文艺工作成效，指出文化自信更加坚定、文艺创作更加繁荣、文艺惠民更加深入、'
                '文化影响更加广泛，并对文艺战线提出五点希望：一是讴歌时代、书写人民，把弘扬真善美作为创作主旋律，抵制历史虚无主义'
                '和拜金主义等不良倾向；二是深入生活、精耕细作，破解有数量缺质量、有“高原”缺“高峰”问题；三是遵循规律、优化环境，'
                '促进人才辈出、坚持德艺双馨；四是深化改革、改进管理，破除唯票房唯流量，研究人工智能对文艺创作提出的新课题；'
                '五是以艺通心、美美与共，推动中华文化更好走向世界。讲话要求各级党委和政府贯彻党的文艺路线方针政策，'
                '选优配强文艺单位领导班子。（中国政府网）'),
    'urls': [d_report['url'], d_speech['url']],
    'items': [
        {'media': '中国政府网·要闻', 'title': '习近平在中国文联第十二次全国代表大会 中国作协第十一次全国代表大会开幕式上强调 坚定文化自信 矢志创新创造 努力实干担当'},
        {'media': '中国政府网·要闻', 'title': '习近平：在中国文联十二大、中国作协十一大开幕式上的讲话'},
    ],
}]

dom_exclude_urls = [
    d_report['url'], d_speech['url'],
    pick_dom('VIDEdVsfRLQ3vFvwTFPX7xKG261208')['url'],      # 冰岛贺电（cctv 重复，保留 gov.cn 版）
    pick_dom('ARTIYAE8YrpMw3vb21Nb1FWH261208')['url'],      # 校园餐（12-07 期已发，评述性一线见闻）
    pick_dom('ARTIkI8Xh2i0yLzbGvCBGMBH261209')['url'],      # 一见·历次中央经济工作会议（回顾评述）
    pick_dom('ARTIFNcknjINrOIb56LAiOSB261209')['url'],      # 深化反腐败国际合作（学习体会类评述）
    pick_dom('content_30195474')['url'],                    # 以旧换新（规划落实进度条综述）
    pick_dom('t20261208_12074955')['url'],                  # 沈敏娟会见文莱大使（司局级会见）
]

ov = {
    'date': TODAY,
    'skip_diplo': True,
    'coverage_note': '本期为 12 月 8 日至 9 日合刊（12 月 8 日休刊，本期补足两日要闻）',
    'intl_include': intl_include,
    'intl_exclude_urls': merged_intl,
    'intl_custom': intl_custom,
    'dom_exclude_urls': dom_exclude_urls,
    'dom_custom': dom_custom,
    'dom_order': [d_report['url']],
}

shutil.copy(f'{BASE}/data/brief-override.json', f'{BASE}/data/brief-override.json.bak-20261207')
json.dump(ov, open(f'{BASE}/data/brief-override.json', 'w'), ensure_ascii=False, indent=1)

# 回读校验
back = json.load(open(f'{BASE}/data/brief-override.json'))
print('✅ json.load OK | date=', back['date'], '| skip_diplo=', back['skip_diplo'])
print('intl_include:', len(back['intl_include']), '| intl_exclude:', len(back['intl_exclude_urls']),
      '| intl_custom:', len(back['intl_custom']), '| dom_exclude:', len(back['dom_exclude_urls']),
      '| dom_custom:', len(back['dom_custom']))

# 预估条数
intl_hi = [a for a in I if (a.get('priority_score') or 0) >= 88]
excl = {norm(u) for u in back['intl_exclude_urls']}
inc = {norm(u) for u in back['intl_include']}
intl_cnt = len([a for a in intl_hi if norm(a.get('url')) not in excl]) + sum(len(c['urls']) and 1 for c in back['intl_custom']) \
    + len([a for a in I if norm(a.get('url')) in inc and (a.get('priority_score') or 0) < 88])
dom_hi = [a for a in D if (a.get('priority_score') or 0) >= 80]
dexcl = {norm(u) for u in back['dom_exclude_urls']}
dom_cnt = len([a for a in dom_hi if norm(a.get('url')) not in dexcl]) + len(back['dom_custom'])
print(f'预估：国际 {intl_cnt} 条（≥88 {len(intl_hi)} 条 / 合并 {len(back["intl_custom"])} 条 / include {len(back["intl_include"])} 条）')
print(f'预估：国内 {dom_cnt} 条（≥80 {len(dom_hi)} 条 / custom {len(back["dom_custom"])} 条 / exclude {len(back["dom_exclude_urls"])} 条）')

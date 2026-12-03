#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-03 信息日报 override 构建（免确认直发第 43 期）

规则要点：
- intl_custom / dom_custom 综合条：urls 保留全部原文链接，items 罗列「媒体 · 侧面」+ 中文标题
- 被合并的原条目 URL 全部写入 *_exclude_urls，避免重复
- 跨期去重：与 12-02 期已发条目求交集（金正恩茶叙/读懂中国复信/丁薛祥论坛/太空武器）
"""
import json, sys

OV = 'data/brief-override.json'
ND = json.load(open('data/news-data.json'))
CD = json.load(open('data/china-news.json'))
INTL = ND['archive']['2026-12-03']
DOM = CD['archive']['2026-12-03']
INTL_URLS = {a['url'] for a in INTL}
DOM_URLS = {a['url'] for a in DOM}


def pick_intl(frag):
    hit = [a for a in INTL if frag in a.get('url', '')]
    assert len(hit) == 1, f'intl 片段 {frag} 命中 {len(hit)}'
    return hit[0]['url']


def pick_dom(frag):
    hit = [a for a in DOM if frag in a.get('url', '')]
    assert len(hit) == 1, f'dom 片段 {frag} 命中 {len(hit)}'
    return hit[0]['url']


# ---------- 国际综合条 ----------
u_st = pick_intl('straitstimes.com/world/united-states/nvidias-jensen-huang')
u_ft_teter = pick_intl('cb35c556')
u_bbc_huang = pick_intl('ckjrej1x8zdno')
u_bbg_spy = pick_intl('alleged-chinese-spy')
u_bbg_lutnick = pick_intl('lutnick-to-be-interviewed')
u_nyt_servers = pick_intl('nvidia-china-ai-chips.html')
u_bbg_dayone = pick_intl('dayone-cut-links')
u_bbg_kim = pick_intl('kim-jong-un-heads-home')
u_scmp_tianjin = pick_intl('3376628')
u_ft_redcarpet = pick_intl('8cb3bb86')
u_scmp_rubio = pick_intl('3376634')
u_scmp_pla = pick_intl('3376620')
u_bbg_pla = pick_intl('china-holds-air-patrols-in-east-china-sea')

S1 = {
    'title': '综合：黄仁勋赴参院听证前改口“查清到底”，总法律顾问证词与之矛盾',
    'title_en': "Nvidia's Huang vows to 'get to the bottom' of chip diversion as counsel's testimony contradicts him",
    'category': '中美博弈',
    'source': '综合',
    'priority_score': 1000,
    'urls': [u_st, u_ft_teter, u_bbc_huang, u_bbg_spy, u_bbg_lutnick],
    'items': [
        {'media': '海峡时报 · 听证口径变化', 'title': '黄仁勋改口称要“查清”芯片转运，总法律顾问证词与之矛盾'},
        {'media': '金融时报 · 总法闭门取证', 'title': '英伟达总法律顾问作证与黄仁勋说法矛盾，议员批“令人震惊的无知”'},
        {'media': 'BBC · 国会反应', 'title': '共和党人称黄仁勋在涉华间谍风波中作证回避，存在“蓄意视而不见”'},
        {'media': '彭博社 · 人事牵连', 'title': '议员称：被怀疑为中国情报人员者曾向黄仁勋求职英伟达'},
        {'media': '彭博社 · 后续质询', 'title': '美参院将于12月17日就英伟达问题公开质询卢特尼克'},
    ],
    'summary': (
        '英伟达首席执行官黄仁勋在12月3日出席参议院银行委员会公开听证前发布书面声明，一改此前口径，'
        '称公司“想要查清到底”——即关键亚洲客户是否将受管制芯片转运至中国，并表示将继续调查、'
        '配合任何针对Megaspeed的政府问询。12月1日众议院外交事务委员会与中国问题特别委员会闭门听证开场时，'
        '他仍称“据我所知Megaspeed没有向中国转运芯片”，此次改为“我当时不相信Megaspeed在向中国转运芯片”，'
        '并承认已看到相关媒体报道。12月2日，公司总法律顾问蒂姆·泰特就同一问题接受上述委员会闭门取证，'
        '据参与问询的议员转述，其证词与黄仁勋前一日说法存在多处矛盾，有议员批评泰特对关键细节'
        '“令人震惊地一无所知”，认为公司对先进AI芯片是否经新加坡等地流向中国的审查存在系统性盲区。'
        '争议另一焦点是前Megaspeed高管爱丽丝·黄：议员披露她曾向黄仁勋请求在英伟达谋职，'
        '众议院外交事务委员会主席马斯特称黄仁勋承认曾将自己的电子设备留在她处；黄仁勋在预备声明中'
        '称从未向她提供任何敏感或机密信息，也不认为她是情报人员。国会追责仍在延伸，'
        '参议院已定于12月17日就英伟达问题公开质询商务部长卢特尼克。'
    ),
}

S2 = {
    'title': '综合：近400台受管制英伟达服务器流入三家中企，供应链合作方开始切割',
    'title_en': 'Nearly 400 Nvidia servers with restricted AI chips found at Chinese firms linked to Alice Huang',
    'category': '中美博弈',
    'source': '综合',
    'priority_score': 1000,
    'urls': [u_nyt_servers, u_bbg_dayone],
    'items': [
        {'media': '纽约时报 · 文件证据', 'title': '近400台英伟达高端AI服务器流入与黄乐关联的三家中国企业，含28台Blackwell'},
        {'media': '彭博社 · 供应链切割', 'title': '与爱丽丝·黄有关联：DayOne切断与Megaspeed的业务往来'},
    ],
    'summary': (
        '《纽约时报》查阅中国境内企业登记与央行备案文件发现，近400台搭载英伟达H100、H200芯片的服务器'
        '最终流入内蒙古、上海、安徽三家公司，均与因与黄仁勋的私人关系受到美方审查关注的前Megaspeed高管黄乐及其家属存在关联；'
        '其中28台搭载Blackwell处理器的服务器经中间供应商宜兴智汇信息科技，以约1500万美元售予江苏利通电子，'
        '而美国从未批准Blackwell对华出口。相关文件多在中国人民银行登记，时间早于2025年12月'
        '特朗普应黄仁勋游说允许H200对华销售的时点；服务器由超微电脑与台湾技嘉制造，'
        '技嘉保修记录显示多数H100、H200服务器的保修自2024年3月至2025年8月启动。'
        '合规压力正向产业链外溢：数据中心运营商DayOne已切断与新加坡云服务商Megaspeed的业务往来，'
        '后者因涉嫌将受管制芯片转运中国，正接受美国商务部与司法部调查。'
    ),
}

S3 = {
    'title': '综合：金正恩结束首次对华国事访问，中朝重申“首要战略任务”但核分歧未解',
    'title_en': "Kim Jong Un ends China state visit with Xi's backing as nuclear rift lingers",
    'category': '中国外交',
    'source': '综合',
    'priority_score': 1000,
    'urls': [u_bbg_kim, u_scmp_tianjin, u_ft_redcarpet, u_scmp_rubio],
    'items': [
        {'media': '彭博社 · 访问收官', 'title': '金正恩带着习近平的支持回国，核裂痕仍在'},
        {'media': '南华早报 · 天津行程', 'title': '金正恩结束对华国事访问，最后一站天津'},
        {'media': '金融时报 · 礼宾规格', 'title': '习近平以与特朗普同等的红毯规格接待金正恩'},
        {'media': '南华早报 · 美方反应', 'title': '鲁比奥：特朗普“并不急于”与金正恩会晤'},
    ],
    'summary': (
        '朝鲜领导人金正恩12月2日在天津结束其首次对华国事访问。访华期间，他把发展对华关系称为朝鲜的'
        '“首要战略任务”；2日上午习近平在中南海与其茶叙，承诺加强中朝党际交流，彭丽媛与金正恩夫人李雪主'
        '共同出席，茶叙后设午宴，蔡奇、王毅参加。天津行程包括参观港口与产业设施，显示双方在经济与物流'
        '合作上的关注；据韩联社援引多方消息，金正恩已于周三晚间在天津登上专列启程回国。礼宾层面，'
        '北京以与特朗普访华相当的规格接待金正恩，分析认为意在强化半岛议题上的伙伴关系与对美筹码。'
        '美方保持观望，国务卿鲁比奥2日称特朗普“并不急于”与金正恩会晤，但若有机会并不排斥。'
        '双方在朝鲜核武地位表述上仍有保留，加之俄朝军事合作因素，中朝在“无核化”上的实际共识内容尚待观察。'
    ),
}

S4 = {
    'title': '综合：解放军东部战区在东海开展战备巡航，日方称“不可接受”',
    'title_en': 'PLA mounts East China Sea combat-readiness air patrols in response to Japan',
    'category': '中欧与盟友',
    'source': '综合',
    'priority_score': 1000,
    'urls': [u_scmp_pla, u_bbg_pla],
    'items': [
        {'media': '南华早报 · 巡航与日方回应', 'title': '解放军在东海开展战备空中巡航，回应日方“挑衅”'},
        {'media': '彭博社 · 中方表态', 'title': '解放军近期在东海上空战备巡航，回应日本“挑衅”'},
    ],
    'summary': (
        '解放军东部战区12月2日宣布组织军机在东海相关空域开展战备巡航，发言人徐承华称这是'
        '“对日方近期一系列侵权挑衅活动的必要回应”，战区部队“时刻保持高度戒备”。据日方联合参谋部，'
        '上月多日发现中国Y-9情报机与TB-001侦察打击一体无人机在东海活动，包括11月25日的协同飞行；'
        '巡航多位于九州以北男女群岛至冲绳本岛走廊的平行空域；周二另有三舰编队（055型拉萨舰、'
        '052D型西宁舰、054A型盐城舰）经对马海峡由日本海进入东海。此次表态紧随11月26日中国海警'
        '在钓鱼岛海域驱离日本渔船引发的35小时对峙，中方已向日方提出正式外交抗议。日方12月3日回应'
        '称中方说法“不可接受”，内阁官房长官木原稔表示日本将保持警惕以确保国家安全，'
        '但未明确是否提出抗议。日本正推进修改三份防务文件，拟五年内将防务开支提升至近60万亿日元。'
    ),
}

INTL_CUSTOM = [S1, S2, S3, S4]

# ---------- 国际纳入（<88 但按用户优先级手动纳入） ----------
INTL_INCLUDE = [
    pick_intl('tin-mill'),          # 镀锡板双反终裁 86
    pick_intl('4773cec0'),          # 美生物科技支持限制对华投资 86
    pick_intl('battery-st'),        # 美防部与七国电池标准 85
]

# ---------- 国际剔除 ----------
INTL_EXCLUDE = [
    # 已被综合条吸收的原条目
    u_st, u_ft_teter, u_bbc_huang, u_bbg_spy, u_bbg_lutnick,
    u_nyt_servers, u_bbg_dayone, u_bbg_kim, u_scmp_tianjin, u_ft_redcarpet,
    u_scmp_rubio, u_scmp_pla, u_bbg_pla,
    # 数据缺陷：URL slug 与标题/摘要不符（实为 11-30 合规声明旧稿，且 12-01 期已覆盖）
    pick_intl('11-hour-interview-transcript'),
    # 跨期重复：12-02 期已发（茶叙 / 太空武器 bbc.co.uk 同稿）
    pick_intl('3376544'),
    pick_intl('cqzjr0mk9g1do'),
    # 偏离关注面：门罗主义文告（西半球）
    pick_intl('monroe-doctrine'),
    # 与国内「人形机器人伦理国标公示」同事件，保留官方源
    pick_intl('cf496c43'),
]

# ---------- 国内 ----------
u_li_dialogue = pick_dom('content_7087805')
u_li_meet = pick_dom('content_7087843')

D1 = {
    'title': '李强在厦门举行“1+10”对话会，并会见世行、IMF、WTO负责人',
    'category': '高层动态',
    'source': '综合',
    'urls': [u_li_dialogue, u_li_meet],
    'items': [
        {'media': '中国政府网 · 对话会', 'title': '李强同主要国际经济组织负责人举行“1+10”对话会'},
        {'media': '中国政府网 · 双边会见', 'title': '李强分别会见世界银行、国际货币基金组织、世界贸易组织负责人'},
    ],
    'summary': (
        '12月2日，国务院总理李强在厦门同主要国际经济组织负责人举行“1+10”对话会，新开发银行、世界银行、'
        '国际货币基金组织、世贸组织、联合国贸发会议、国际劳工组织、经合组织、国际清算银行、'
        '金融稳定理事会和亚投行负责人出席。今年是中国与主要国际经济组织对话机制建立10周年，'
        '本届主题为“以创新推动持续增长，以开放促进共同发展”。李强指出，中国对世界经济的贡献正从'
        '“规模与数量”向“质量与效益”跃升：作为超级买家不断拓展全球贸易市场空间，作为超级卖家'
        '在全球产供链出现“断链”风险时积极补上缺口，作为创新大国坚持推进开源路线、'
        '降低全球产业转型升级的技术门槛和成本。同日，李强分别会见世界银行行长彭安杰、'
        '国际货币基金组织总裁格奥尔基耶娃和世贸组织总干事伊维拉，表示中方愿同各国际经济组织'
        '加强沟通协调，共同维护多边主义和自由贸易，推动完善全球经济治理；各方高度评价中国对'
        '世界经济增长的重要贡献，愿深化在减贫发展、宏观政策协调、维护多边贸易体制等领域的合作。'
    ),
}

DOM_EXCLUDE = [
    u_li_dialogue, u_li_meet,
    # 跨期重复：12-02 期已发（茶叙 / 复信读懂中国之友 / 丁薛祥出席论坛预告）
    pick_dom('content_7087807'),
    pick_dom('content_7087788'),
    pick_dom('content_7087827'),
    # 摘要 161 字截断 + 例行任免
    pick_dom('content_7087833'),
    # 偏离关注面：残疾人白皮书 / 求职安全教育 / 全总算法协商 / 中老铁路五周年
    pick_dom('content_7087797'),
    pick_dom('601983'),
    pick_dom('13702841386956624153'),
    pick_dom('content_7087826'),
]

OVERRIDE = {
    'date': '2026-12-03',
    'skip_diplo': True,
    'intl_include': INTL_INCLUDE,
    'intl_exclude_urls': INTL_EXCLUDE,
    'intl_custom': INTL_CUSTOM,
    'dom_custom': [D1],
    'dom_exclude_urls': DOM_EXCLUDE,
    'dom_order': [u_li_dialogue],
}

# 校验：所有引用 URL 必须真实存在于今日组
for u in INTL_INCLUDE + INTL_EXCLUDE:
    assert u in INTL_URLS, f'国际 URL 不在今日组: {u}'
for u in DOM_EXCLUDE:
    assert u in DOM_URLS, f'国内 URL 不在今日组: {u}'
for c in INTL_CUSTOM:
    for u in c['urls']:
        assert u in INTL_URLS, f'综合条 URL 不在今日组: {u}'
    assert len(c['urls']) == len(c['items']), f"{c['title']} urls/items 数不等"
for c in [D1]:
    for u in c['urls']:
        assert u in DOM_URLS, f'国内综合条 URL 不在今日组: {u}'

json.dump(OVERRIDE, open(OV, 'w'), ensure_ascii=False, indent=2)
back = json.load(open(OV))
assert back['date'] == '2026-12-03' and back['skip_diplo'] is True
print('override 写入成功')
print('intl_include', len(INTL_INCLUDE), '| intl_exclude', len(INTL_EXCLUDE),
      '| intl_custom', len(INTL_CUSTOM), 'urls', sum(len(c['urls']) for c in INTL_CUSTOM))
print('dom_custom', 1, 'urls', len(D1['urls']), '| dom_exclude', len(DOM_EXCLUDE), '| dom_order', 1)
for c in INTL_CUSTOM + [D1]:
    print(' -', c['title'], '|', len(c['summary']), '字 |', len(c['urls']), '链接')

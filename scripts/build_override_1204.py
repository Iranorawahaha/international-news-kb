#!/usr/bin/env python3
"""2026-12-04 日报 override 构建器
规则：所有条目用 URL 片段唯一命中（禁用看板序号），命中数必须 == 1，写完 json.load 回读。
"""
import json
import os
import shutil

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ND = os.path.join(BASE, "data", "news-data.json")
CD = os.path.join(BASE, "data", "china-news.json")
OV = os.path.join(BASE, "data", "brief-override.json")
TODAY = "2026-12-04"

# ---------- 国际 ----------
# 综合 S1：黄仁勋参院公开听证
S1_FRAGS = [
    "cmrrgn7k29wdo",                                  # BBC
    "nvidia-ceo-jensen-huang-senate-committee-affair",  # 卫报
    "nvidias-huang-faces-blistering-senate-grilling",   # 华盛顿邮报
    "nvidia-tim-teter-congress",                        # 纽约时报（与泰特矛盾）
    "1a0de6c1-1796-4b4a-b803-87d56a705c49",             # 金融时报 六个时刻
    "nvidia-s-huang-strikes-conciliatory-tone",         # 彭博社 共和党裂痕
]
# 综合 S2：泰特闭门证词
S2_FRAGS = [
    "nvidia-lawyer-says-chinese-tech-giants",           # 路透社 阿里字节反馈
    "nvidias-general-counsel-suggests-chinese-military",  # 纽约时报 军工企业影响规则
    "nvidia-agreed-keep-key-tech",                      # 路透社 迈络思收购承诺
]
# 单条保留
SINGLE_FRAGS = [
    "congress-moves-closer-to-adopting-tougher-china-ai-chip-curbs",  # 彭博 93
    "2026-24549",                                                     # USTR 301 92
    "article/3376787",                                                # SCMP 邱文星 90
    "article/3376733",                                                # SCMP 野村 90
    "bytedance-s-brazil-data-center-push-hits-snag",                  # 彭博 90
    "article/3376760",                                                # SCMP 珠海航展 90
    "article/3376715",                                                # SCMP 五角大楼矿产 89
    "article/3376714",                                                # SCMP 黄岩岛 88
    "china-moves-us-scholar-min",                                     # 路透 敏津 88
    "stellantis-eyes-chinese-automaker-partner",                      # 路透 Stellantis 88
]
# 低分补入（intl_include）
INCLUDE_FRAGS = [
    "china-set-to-map-out-2027-economic-plans",  # 彭博 87 中央经济工作会议前瞻
]
# 主动剔除（含已并入综合的原条目）
EXCLUDE_FRAGS = [
    # 已并入 S1
    "cmrrgn7k29wdo",
    "nvidia-ceo-jensen-huang-senate-committee-affair",
    "nvidias-huang-faces-blistering-senate-grilling",
    "nvidia-tim-teter-congress",
    "1a0de6c1-1796-4b4a-b803-87d56a705c49",
    "nvidia-s-huang-strikes-conciliatory-tone",
    # 已并入 S2
    "nvidia-lawyer-says-chinese-tech-giants",
    "nvidias-general-counsel-suggests-chinese-military",
    "nvidia-agreed-keep-key-tech",
    # 剔除：中文信源（国际板禁用）
    "cls.cn/detail/xk/2552449",
    # 剔除：跨期重复
    "state.gov/releases/office-of-the-spokesman/2026/12/8th-meeting",  # = 12-03 国际03
    "article/3376663",                                                 # 沈晓明 = 12-03 国内05
    "north-koreas-kim-says-china-visit-advanced-ties",                 # 金正恩返朝 = 12-03 国际10
    "china-proposes-emotions-kill-switch",                             # 人形机器人伦理 = 12-03 国内13
    # 剔除：跨板同事件（国内 04 中央军委选人用人通稿已发）
    "article/3376738",
    # 剔除：与 S1 内彭博/华邮条内容重叠
    "senators-grilled-jensen-huang",
    # 剔除：URL 截断且无法核验
    "republicans-say-nvidias-top-lawyer",
    # 剔除：偏离关注面 / 个人隐私向
    "president-trump-signs-landmark-permitting-reform",
    "huang-s-new-revelations-on-affairs",
    "where-world-is-alice-huang",
]

# ---------- 国内 ----------
DOM_KEEP_FRAGS = [
    "ARTIP2Z5Cfpn0lOxTT47pR5j261203",          # 元首 非遗
    "content_7087934",                          # 元首 文献选编
    "ARTIAo5X9OcFcfmBRhY3FiQC261203",           # 高层 军委选人用人
    "content_7087920",                          # 高层 王小洪
    "t20261203_12072531",                       # 高层 王毅卢森堡
    "content_30194579",                         # 高层 彭清华俄杜马
    "item_id=17005772537785801427",             # 人事 余祖俊
    "t20261203_12072584",                       # 部委 外交部记者会
    "art_7c028d8e3fd349d6b1a8d91ca3cfc0d5",     # 部委 商务部服贸
    "ARTIkfu2G5DaD2cboaszMcs9261204",           # 部委 疾控流感
    "t20261203_1409250",                        # 经贸 发改委46项目
    "f2a16a29da2f4b7f92f119e75c598cc2",         # 经贸 央行逆回购
    "6fb52f270ef24be99ae6a5c48e1f3b95",         # 政策 优生优育
    "c1662004999980015209",                     # 政策 民政助扶万家
]
DOM_EXCLUDE_FRAGS = [
    "ARTIv96YVg3F5KU7TkdgbjMG261203",  # 复信反响（12-02 已发复信）
    "content_30194566",                # 王沪宁陪同金正恩访津（12-03 国际10 同事件）
    "item_id=16759981322521685135",    # 国资委创新联合体（12-02 事件 + SPA 页）
    "ARTIo6uV80t4YgxCS6b4oqxg261203",  # 基础教育意见（12-03 国内11 已发）
    "content_30194584",                # 最高法答记者问（党建评述类）
]


def match(group, frags, label):
    urls = []
    for fr in frags:
        hit = [a.get("url") for a in group if fr in (a.get("url") or "")]
        assert len(hit) == 1, f"[{label}] 片段 {fr} 命中 {len(hit)} 条: {hit}"
        urls.append(hit[0])
    assert len(urls) == len(set(urls)), f"[{label}] 存在重复 URL"
    return urls


def main():
    with open(ND) as f:
        nd = json.load(f)
    with open(CD) as f:
        cd = json.load(f)
    intl_group = nd["archive"][TODAY]
    dom_group = cd["archive"][TODAY]

    s1 = match(intl_group, S1_FRAGS, "S1")
    s2 = match(intl_group, S2_FRAGS, "S2")
    singles = match(intl_group, SINGLE_FRAGS, "SINGLE")
    include = match(intl_group, INCLUDE_FRAGS, "INCLUDE")
    intl_exclude = match(intl_group, EXCLUDE_FRAGS, "EXCLUDE")
    dom_keep = match(dom_group, DOM_KEEP_FRAGS, "DOM_KEEP")
    dom_exclude = match(dom_group, DOM_EXCLUDE_FRAGS, "DOM_EXCLUDE")

    # 一致性：keep + 综合内 + exclude 之外，今日 ≥88 池应被完全覆盖
    pool = [a["url"] for a in intl_group if int(a.get("priority_score") or 0) >= 88]
    accounted = set(s1) | set(s2) | set(singles) | set(intl_exclude)
    missing = [u for u in pool if u not in accounted]
    assert not missing, f"国际 ≥88 池未处置: {missing}"

    ov = {
        "date": TODAY,
        "skip_diplo": True,
        "intl_include": include,
        "intl_exclude_urls": intl_exclude,
        "intl_custom": [
            {
                "title": "综合：黄仁勋参院公开听证遭两党轮番质询，承认相信芯片被走私入华",
                "title_en": "Jensen Huang tells Senate he believes Nvidia chips were smuggled into China as lawmakers grill him for three hours",
                "category": "中美博弈",
                "source": "综合",
                "priority_score": 1000,
                "urls": s1,
                "items": [
                    {"media": "BBC · 听证核心表述", "title": "黄仁勋：相信英伟达芯片正被走私入华，但未向受限客户售芯"},
                    {"media": "卫报 · 刑事责任", "title": "沃伦指其“向国会撒谎、这是重罪”，称将推动移交司法部"},
                    {"media": "华盛顿邮报 · 现场交锋", "title": "两党轮番质询，有议员当面斥其“出卖了你的国家”"},
                    {"media": "纽约时报 · 证词矛盾", "title": "议员称黄仁勋与法务长泰特就关键时间点提供相互矛盾信息"},
                    {"media": "金融时报 · 六个时刻", "title": "从芯片流向到个人关系全面交锋，听证持续约三小时"},
                    {"media": "彭博社 · 党内裂痕", "title": "作证暴露共和党在对华业务与特朗普力挺其复职上的分歧"},
                ],
                "summary": "英伟达首席执行官黄仁勋12月3日出席参议院银行委员会约三小时的公开听证。他在开场陈述与答问中表示，相信搭载英伟达芯片的电脑正被走私至中国，但英伟达并未把受出口限制的芯片卖给任何其认为正在或将会转运至中国的客户；他称芯片供应链“非常长而复杂”，英伟达向电脑制造商供货，产品可能被转运他处或用于数据中心，公司无法独自掌控全部流向。委员会主席、共和党参议员斯科特回应称，其自认多重要并不重要，问题在于国家安全受威胁；民主党首席议员沃伦以其今年早前接受彭博采访时称“无证据显示芯片走私”质问其是否撒谎，并警告宣誓后作伪证将遭起诉。会后沃伦对记者称她认为黄仁勋“向国会撒谎、这是重罪”，将推动把案件移交司法部追究刑事责任，并称特朗普等政府官员持有英伟达股票是“重大腐败丑闻”；参议院民主党领袖舒默称听证会“对黄仁勋只是开始”。质询聚焦芯片如何流入中国、他与黄乐的关系以及安全许可披露义务，有共和党议员当面斥其“出卖了你的国家”，两党罕见形成一致施压态势。据纽约时报报道，议员称黄仁勋与法务长泰特在关键时间点上提供了相互矛盾的信息，尤其是公司何时知悉 Megaspeed 可能向中国转运芯片、以及黄本人对相关交易的了解程度，此事将成为后续传票与公开听证的重点。彭博社指出，这场作证也暴露出共和党内部在英伟达对华业务与特朗普力挺其复职一事上的分歧，多名共和党议员与民主党人一道质疑出口合规，认为行政部门在复职一事上介入过深。",
            },
            {
                "title": "综合：英伟达总法闭门证词：阿里、字节参与美方对华售芯规则反馈，迈络思收购附技术留存承诺",
                "title_en": "Nvidia general counsel says Alibaba, ByteDance gave input on US chip sale guardrails; Mellanox deal included tech-retention pledge",
                "category": "中美博弈",
                "source": "综合",
                "priority_score": 1000,
                "urls": s2,
                "items": [
                    {"media": "路透社 · 规则反馈", "title": "阿里、字节等曾就美方对华售芯条件提出修改意见，泰特代为转达"},
                    {"media": "纽约时报 · 规则影响", "title": "议员称涉军名单中的中国企业间接影响美国芯片规则最终形态"},
                    {"media": "路透社 · 迈络思收购", "title": "为获中方批准 2020 年收购，承诺不将关键技术转移至美国"},
                ],
                "summary": "众议院外交事务委员会披露，美国商务部今年初向英伟达提供拟对华销售 H200 芯片的条件草案后，英伟达向阿里巴巴、字节跳动并可能包括腾讯、百度征询意见，这些企业提出修改建议，法务长泰特随后参加与美政府机构的电话会议转达中方企业立场；目前不清楚商务部是否采纳。根据该委员会提供的泰特闭门作证摘要，负责出口管制的商务部官员凯斯勒向泰特提供拟议管制条件并要求其加入电话会议汇总中方企业意见，凯斯勒还允许泰特就 Megaspeed 调查与商务部执法官员交谈，后者告知其提供在办案件信息“极不寻常”。委员会同时称，2025年12月至2026年5月美方批准向中企出货近90万颗英伟达与 AMD 芯片，买家含阿里、腾讯、百度、比亚迪，均在五角大楼涉军企业名单上。纽约时报刊登的议员转述称，泰特暗示部分被列入涉军名单的中国企业通过对美方拟议条件的意见反馈，间接影响了美国芯片出口规则的最终形态，议员据此认为商务部在规则制定过程中存在程序瑕疵。另一项披露来自众议院中国问题特别委员会主席穆勒纳尔：泰特在闭门面谈中称，为获得中国批准其2020年以70亿美元收购以色列网络公司迈络思，英伟达同意不将关键技术转移至美国；穆勒纳尔未说明涉及何种技术、留存何处及承诺是否仍有效，英伟达拒绝置评，中国市场监管总局未回应。中国批准是该交易最后一道主要监管关卡，2020年4月监管总局附加七项条件，其中两项保密。",
            },
        ],
        "dom_custom": [],
        "dom_exclude_urls": dom_exclude,
        "dom_order": [],
    }

    assert len(ov["intl_custom"]) == 2
    shutil.copy(OV, OV + ".bak-20261203")
    with open(OV, "w") as f:
        json.dump(ov, f, ensure_ascii=False, indent=2)
    with open(OV) as f:
        back = json.load(f)
    assert back["date"] == TODAY and len(back["intl_custom"]) == 2

    print(f"✅ override 写入完成")
    print(f"   intl_include {len(include)} / intl_exclude {len(intl_exclude)}")
    print(f"   S1 urls {len(s1)} / S2 urls {len(s2)} / 单条 {len(singles)}")
    print(f"   dom 保留 {len(dom_keep)} / 剔除 {len(dom_exclude)}")
    print(f"   预计卡片：国际 {2 + len(singles)} + 国内 {len(dom_keep)} = {2 + len(singles) + len(dom_keep)}")


if __name__ == "__main__":
    main()

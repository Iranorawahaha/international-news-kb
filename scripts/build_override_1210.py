#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-10 日报 override 生成：URL 片段唯一命中 + assert + json.load 回读。"""
import json

nd = json.load(open('data/news-data.json'))['archive']['2026-12-10']
cd = json.load(open('data/china-news.json'))['archive']['2026-12-10']

def u(group, frag):
    hits = [a['url'] for a in group if frag in a['url']]
    assert len(hits) == 1, f'片段 {frag} 命中 {len(hits)} 条: {hits}'
    return hits[0]

# ---- 国际 ----
# 综合条 S1 三源（英伟达芯片案 12-09 新进展）
U01 = u(nd, '041d7b36')                       # FT 英伟达延迟财报自曝传票
U11 = u(nd, 'megaspeed-denies')               # 华邮 Megaspeed 否认
U13 = u(nd, 'nvidia-reviews-security-clearance')  # 彭博 审查安全许可
# 低分补充（AI·科技 / 中欧与盟友）
U10 = u(nd, '01nm-x-ray')                     # SCMP 0.1nm X射线
U14 = u(nd, 'canada-unveils-responsible-china-pivot')  # SCMP 加拿大对华政策
U15 = u(nd, 'broadcom-s-forecast')            # 彭博 博通AI收入
U18 = u(nd, '83cf47c2')                       # FT Nscale 暂停数据中心

# ---- 国内剔除 ----
D02 = u(cd, 'content_7088267')                # 贺电佛得角总统
D21 = u(cd, 'ARTIEcplFv6UVGyekJU9O7oF')       # 社保基金考核（常规低分）
D22 = u(cd, 't20261210_161922')               # 铁路运行图（常规低分）

ov = {
    "date": "2026-12-10",
    "skip_diplo": True,
    "intl_include": [U10, U14, U15, U18],
    "intl_exclude_urls": [U01],  # 01 已并入综合条 S1，从原列表移除避免重复
    "intl_custom": [
        {
            "title": "综合：英伟达芯片转运案多线发酵，10-Q 自曝传票、Megaspeed 否认、公司审查安全许可",
            "title_en": "Nvidia discloses subpoena in delayed filing as Megaspeed denies, firm reviews security clearances",
            "category": "中美博弈",
            "source": "综合",
            "priority_score": 1000,
            "summary": "英伟达芯片转运调查在 12 月 9 日出现三条新进展。公司在赶在延期截止前补交的 10-Q 季报中首次自曝，已就新加坡云服务商 Megaspeed 相关芯片转运收到美国司法部传票，并警告因审查一名未披露客户经台湾的芯片交付是否违反出口管制，可能面临「重大」罚款并需重述此前财报；财报同时披露复职的黄仁勋同意年薪降至 1 美元、至 2028 财年放弃现金奖金。Megaspeed 同日发表声明正面否认，称从未授权中国商人邵树伟代表公司行事、从未指示任何人走私芯片，与司法部此前指控形成交锋。彭博社则报道，英伟达正就公司及员工持有的政府安全许可是否符合规程展开内部审查，国会追问持续升温，事件已从个人丑闻扩展至企业治理与国家安全层面。（金融时报/华盛顿邮报/彭博社）",
            "urls": [U01, U11, U13],
            "items": [
                {"media": "金融时报", "title": "英伟达延迟财报自曝遭传票调查，并预警可能面临巨额罚款和财报重述"},
                {"media": "华盛顿邮报", "title": "Megaspeed 否认授权中国商人转运英伟达芯片，与美司法部指控正面交锋"},
                {"media": "彭博社", "title": "黄仁勋丑闻后英伟达审查政府安全许可合规，国会追问持续升温"}
            ]
        }
    ],
    "dom_exclude_urls": [D02, D21, D22]
}

with open('data/brief-override.json', 'w') as f:
    json.dump(ov, f, ensure_ascii=False, indent=1)

# 回读校验（防止截断的 } 导致静默回退默认配置）
chk = json.load(open('data/brief-override.json'))
assert chk['date'] == '2026-12-10'
assert chk['skip_diplo'] is True
assert len(chk['intl_custom'][0]['urls']) == 3
assert len(chk['intl_include']) == 4
assert len(chk['dom_exclude_urls']) == 3
print('OK override 已写入并回读校验')
print('综合条 URL:', chk['intl_custom'][0]['urls'])
print('include:', chk['intl_include'])
print('dom_exclude:', chk['dom_exclude_urls'])

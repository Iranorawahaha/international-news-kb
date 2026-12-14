#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 日报 override 构建：URL 片段唯一命中 + 断言 + json.load 回读"""
import json, os, shutil

BASE = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50'
OV = f'{BASE}/data/brief-override.json'
ND = f'{BASE}/data/news-data.json'
CD = f'{BASE}/data/china-news.json'

nd = json.load(open(ND))
cd = json.load(open(CD))
intl = nd['archive']['2026-12-14']
dom = cd['archive']['2026-12-14']

def find_intl(frag):
    hits = [a for a in intl if frag in a['url']]
    assert len(hits) == 1, (frag, len(hits))
    return hits[0]['url']

def find_dom(frag):
    hits = [a for a in dom if frag in a['url']]
    assert len(hits) == 1, (frag, len(hits))
    return hits[0]['url']

# 国内排除（重复/无摘要/评述/并入综合）
dom_exclude_idx = [0,1,2,4,5,6,7,8,9,10,11,12,15,16,17,18,19,20,21,23,24,25,27,28,29,30,31,32,33,34,37,38]
dom_exclude_urls = [dom[i]['url'] for i in dom_exclude_idx]

d1_arrive = find_dom('content_7088640')
d1_merz   = find_dom('content_7088688')
d1_eu     = find_dom('content_7088681')
d2_xi     = find_dom('content_7088687')
d2_resp2  = find_dom('ARTIHDjLepjTFfaLFukYOzmh')
d2_ndrc   = find_dom('ARTIGqex8jEQs3RYsa0Jam3I')
d_inc_fin = find_dom('ARTIipcZKBRsZXJZMyyvtIrB')
d_inc_ai  = find_dom('ARTIiovXMXucIQkbNiGuyrfZ')

override = {
  "date": "2026-12-14",
  "skip_diplo": True,
  "coverage_note": "本期为 12 月 14 日单日刊；今日看板刷新任务失败，已补采国际 RSS（331 条）与国内权威信源，重建 12-14 归档组。",
  "intl_exclude_urls": [],
  "intl_include": [],
  "intl_custom": [],
  "dom_exclude_urls": dom_exclude_urls,
  "dom_include": [d_inc_fin, d_inc_ai],
  "dom_custom": [
    {
      "title": "综合：习近平出席G20展开元首外交——抵迈阿密、会默茨、晤冯德莱恩与科斯塔",
      "title_en": "Xi's G20 head-of-state diplomacy: arrives in Miami, meets Merz, von der Leyen and Costa",
      "category": "元首动态",
      "source": "综合",
      "summary": "当地时间12月13日，国家主席习近平应美国总统特朗普邀请乘专机抵达迈阿密，出席二十国集团领导人第二十一次峰会，礼兵分列红毯两侧、美国政府高级官员热情迎接，此次出访正值中美关系关键阶段，习近平将于周一与特朗普举行年内第四次会晤。抵达当晚，习近平先后会见德国总理默茨与欧洲理事会主席科斯塔、欧盟委员会主席冯德莱恩。会见默茨时，习近平指出明年中德将迎来建交55周年，双方要稳定合作预期、拉长成果清单，中德作为世界第二、第三大经济体肩负以合作促发展重任；默茨表示德方坚定奉行一个中国政策。会见欧方领导人时，习近平就发展中欧关系提出三点主张，强调中国不是欧洲问题的制造者、而是帮助欧洲解决问题的同路人，欧盟「去风险」不应减合作、多元化不应「去中国化」，并罕见承认中欧贸易不平衡是发展中的问题、应通过对话实现向上平衡。欧方表示愿共同维护多边主义，携手应对气候变化、人工智能安全治理等全球挑战。（新华社／中国政府网）",
      "urls": [d1_arrive, d1_merz, d1_eu],
      "items": [
        {"media": "中国政府网 · 抵达", "title": "习近平抵达迈阿密出席二十国集团领导人第二十一次峰会"},
        {"media": "中国政府网 · 中德", "title": "习近平会见德国总理默茨：稳定合作预期，拉长成果清单"},
        {"media": "中国政府网 · 中欧", "title": "习近平会见科斯塔、冯德莱恩：多元化不应「去中国化」"}
      ]
    },
    {
      "title": "综合：甘肃会宁5.8级地震救援全面展开——习近平作指示、响应升至二级、发改委拨1亿元",
      "title_en": "Gansu 5.8-magnitude quake rescue: Xi issues directive, response raised to Level II, NDRC allocates 100 million yuan",
      "category": "部委动态",
      "source": "综合",
      "summary": "12月14日5时13分，甘肃白银市会宁县发生5.8级地震，震源深度10公里，造成重大人员伤亡和财产损失，甘肃白银、兰州、定西等地有较强震感。正在美国出席G20峰会的习近平立即作出重要指示，要求全力做好人员搜救、伤员救治，最大限度减少人员伤亡，密切监测震情和天气变化、防范次生灾害，抓紧调拨抢险救援物资、妥善安置受灾群众、确保温暖过冬；李强作出批示要求全面排查受灾情况、加强监测预警和科学施救。根据指示，国务院抗震救灾指挥部、应急管理部将国家地震灾害应急响应由三级提升至二级，并启动国家自然灾害救助二级应急响应，副总理刘国中率有关部门赶赴现场指导。国家发展改革委安排1亿元支持灾后应急恢复。多方救援力量已奔赴灾区，各项工作紧张有序进行。（新华社／央视新闻）",
      "urls": [d2_xi, d2_resp2, d2_ndrc],
      "items": [
        {"media": "中国政府网 · 指示", "title": "习近平对甘肃会宁5.8级地震作出重要指示：最大限度减少人员伤亡"},
        {"media": "央视新闻 · 响应", "title": "国家地震灾害应急响应由三级提升至二级"},
        {"media": "央视新闻 · 资金", "title": "国家发展改革委安排1亿元支持灾后应急恢复"}
      ]
    }
  ],
  "dom_order": [d1_arrive, d2_xi],
}

if os.path.exists(OV):
    shutil.copy(OV, f'{BASE}/data/brief-override.json.bak-20261214-prebuild')
json.dump(override, open(OV, 'w'), ensure_ascii=False, indent=2)

back = json.load(open(OV))
assert back['date'] == '2026-12-14', back['date']
assert back['skip_diplo'] is True
assert len(back['dom_exclude_urls']) == 32
assert len(back['dom_custom']) == 2
for c in back['dom_custom']:
    assert len(c['urls']) >= 2 and len(c['items']) == len(c['urls'])
    assert c['category'] in ('元首动态','高层动态','部委动态','政策发布','经贸动向')
    assert 60 <= len(c['summary']) <= 620, (c['title'][:20], len(c['summary']))
print('OK override written')
print('dom_exclude:', len(back['dom_exclude_urls']), '| dom_custom:', len(back['dom_custom']), '| dom_include:', len(back['dom_include']))

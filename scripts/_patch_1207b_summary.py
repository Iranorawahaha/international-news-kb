#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-07 终版数据修正：南海水炮条摘要改为「路透社报道先行 + 中方口径 + 菲方抗议」的源对齐表述
（原摘要以中方口径开篇，但条目链接为 reuters.com，读者会误判信息来源）
"""
import json, os, shutil

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(BASE, 'data', 'news-data.json')
shutil.copy(F, F + '.bak-20261207b-pre')

d = json.load(open(F))
arr = d['archive']['2026-12-07']
TARGET = 'china-fires-water-cannon-philippine-vessel-south-china-sea-2026-12-06'
NEW = ('路透社 12 月 6 日报道，中国海警船在南海向一艘菲律宾船只喷射水炮。菲方称事发海域属其专属经济区、'
       '中国科考船未获授权从事海洋科学研究，并称中国海警船一度逼近菲巡逻舰“马格巴努亚号”约 73 米，'
       '菲律宾外交部已就此向中方提出外交抗议。中方一侧，中国海警局 12 月 6 日公布现场视频，'
       '新闻发言人姜略表示，12 月 5 日中国“探索二号”科考船在南海东沙以东海域开展海洋调查作业，'
       '菲海警 9701 号船不顾中方多次警告蓄意抵近、严重威胁作业安全，中国海警中建舰依据《海警法》'
       '采取喊话提醒、航路管制、水炮喷射等必要措施，操作正当合法、专业规范。同日中国驻菲律宾大使馆'
       '就美驻菲使馆涉南海言论表态，指美国不是南海问题当事方却选边站队、挑拨是非，并指出美方至今'
       '未批准《联合国海洋法公约》却动辄以《公约》评判中方行为。')

hit = 0
for a in arr:
    if TARGET in a.get('url', ''):
        a['summary'] = NEW
        a['summary_zh'] = NEW
        hit += 1
assert hit == 1, hit
json.dump(d, open(F, 'w'), ensure_ascii=False, indent=1)
json.load(open(F))
print('水炮条摘要已改写，长度', len(NEW))

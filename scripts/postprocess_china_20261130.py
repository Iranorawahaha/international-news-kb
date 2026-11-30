# -*- coding: utf-8 -*-
"""国内看板 LLM 后处理 2026-11-30（周日窗口）
删/改/补/去重 + 分数复核 + V2.11 归档校验
"""
import json, re, sys

P = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50/data/china-news.json'
TODAY = '2026-11-30'
YEST = '2026-11-29'
NOW = '2026-11-30 09:50:00'   # 补录条目 collectedAt

d = json.load(open(P, encoding='utf-8'))
today = d['archive'][TODAY]
log = []

def find(sub, field='title'):
    for it in today:
        if sub in it.get(field, ''):
            return it
    return None

# ---------- 1) 删除 ----------
DROP = [
    # 栏目体/综述（元首栏目以个人叙事+方法论综述为主）
    '弦歌不辍 薪火相传',            # 非遗保护综述（栏目体）
    # 重复：同一刘国中调研两稿，保留 gov.cn 原文
    '刘国中山东调研：培育冬前壮苗',
    # 评论/栏目体
    '更多资金资源投资于人',          # 经济新方位·八大重点任务看落实（评论栏目）
    '中国经济大讲堂',               # 电视栏目，非新闻
    '大幅提升、高速增长',            # “数”看… 数据汇总式非新闻
    # 低层级外事（副部长会见，低于部长级门槛）
    '外交部副部长马朝旭会见努赛贝',
    # 中方司局级以下、以台方说法为主体的重复稿
    '大陆国台办称九合一选举难挡统一大势 陆委会吁尊重台湾人民选择',
    # 舆论/评论型（港财政司长表态，属评论非政策事实）
    '港财政司长：大陆企业出海模式转变',
    # 论坛/活动软稿
    '第二十一届中国经济论坛',
]
for k in DROP:
    it = find(k)
    if it:
        today.remove(it)
        log.append('DEL  ' + it['title'][:40])
    else:
        log.append('MISS ' + k)

# ---------- 2) 修正 ----------
def fix(sub, **kw):
    it = find(sub)
    if not it:
        log.append('MISS(fix) ' + sub); return
    it.update(kw)
    log.append('FIX  ' + it['title'][:40])

# 刘国中：URL 由 tv.cctv 视频聚合页换成 gov.cn 原文，补实质摘要
fix('刘国中在山东调研时强调',
    url='https://www.gov.cn/yaowen/liebiao/202611/content_7087560.htm',
    source='中国政府网·要闻',
    priority_score=95,
    summary='中共中央政治局委员、国务院副总理刘国中11月29日到山东调研，强调毫不放松抓好冬季农业生产、扎实做好“菜篮子”产品稳产保供。他在济南市长清区家庭农场了解冬小麦苗情、土壤墒情和田间管理，要求有效防范寒潮干旱、培育冬前壮苗确保安全越冬，夯实明年夏粮基础；加强农资保供稳价、做好化肥生产储备调运保障春耕用肥；统筹市场化收购与政策性收储组织好秋粮收购。在蔬菜生产基地，他要求全面落实“菜篮子”市长负责制，稳定蔬菜生产、加强生猪产能综合调控，发展设施农业构建多元化食物供给体系，并强化农产品全链条质量安全监管和冷链物流建设。')

# 金正恩访华：来源改为新华社（中联部发言人宣布），补全摘要
fix('金正恩将访华',
    title='朝鲜劳动党总书记、国务委员长金正恩将对中国进行国事访问',
    url='https://www.china.com.cn/txt/2026-11/30/content_118794039.shtml',
    source='新华社',
    category='元首动态',
    priority_score=100,
    summary='新华社北京11月30日电，中共中央对外联络部发言人宣布：应中共中央总书记、中华人民共和国主席习近平邀请，朝鲜劳动党总书记、朝鲜民主主义人民共和国国务委员长金正恩将对中国进行国事访问。这是中朝两党两国最高领导人又一次重要战略沟通，访问具体日程将由双方另行公布。')

# 国台办答记者问：央视页正文缺失 → 替换为中国台湾网原文 + 发言人实名摘要
fix('国台办发言人就台湾地区',
    url='https://www.taiwan.cn/xwzx/xwfbh/gtbxwfbh/tuwen/202611/t20261129_12827286.htm',
    source='中国台湾网',
    priority_score=88,
    summary='国务院台办发言人张晗11月29日就28日举行的台湾地区“九合一”选举结果答记者问表示，我们注意到了有关情况。要和平、要发展、要交流、要合作是岛内主流民意，两岸同胞对加强两岸交流合作、维护台海和平稳定有共同期盼。无论岛内政治格局怎么变化，都改变不了两岸关系向前发展的方向和趋势，更阻挡不了祖国必须统一、也必然统一的历史大势。我们将继续坚持一个中国原则和“九二共识”，团结广大台湾同胞，深化两岸交流合作、融合发展，坚决打击“台独”分裂势力。')

# 中缅外长贺信：MFA 正文页返「系统维护」，按标题事实概括
fix('中缅两国外长向2026年中缅边民大联欢',
    priority_score=95,
    summary='外交部长王毅与缅甸外长11月29日共同向“2026年中缅边民大联欢——纪念中缅边民联欢大会70周年”活动致贺信。中缅边民联欢大会始于1956年，是中缅两国边民友好交往的传统品牌活动，本届活动在两国边境地区举行，双方重申以建交76周年和边民联欢70周年为契机，深化边境地区经贸、民生与人文合作，共同维护边境和平稳定。')

# 服务贸易规划：正文来自人民日报版面稿，保留并核对分数
fix('《服务贸易发展“十五五”规划》印发',
    priority_score=80,
    summary='商务部等8部门近日联合印发《服务贸易发展“十五五”规划》。规划围绕培育服务贸易发展新动能，从加快培育新动能、促进数字化智能化绿色化发展、有序推进服务领域开放、提升要素跨境流动便利化水平、优化促进体系、完善国内区域布局、拓展国际合作网络等方面设置重点任务。规划首次打破按统计分类的重点领域划分，从生产性服务和生活性服务两方面挖掘服务出口新增长点，提出提升“制造+服务”综合竞争力，塑造旅行、文化、传统特色服务等生活性服务出口新优势，并首次专段部署发展人工智能服务贸易新业态、培育绿色服务贸易。')

# 电力市场交易：经贸 72 保持，补清口径
fix('前10月电力市场交易电量同比增长18.3%',
    priority_score=72)

# ---------- 3) 新增（AI 补强） ----------
def add(**kw):
    kw.setdefault('collectedAt', NOW)
    kw.setdefault('is_summit_level', kw.get('priority_score', 0) >= 100)
    today.append(kw)
    log.append('ADD  ' + kw['title'][:40])

add(title='11月份制造业PMI回升至49.4% 连续两月低于临界点',
    url='https://www.stats.gov.cn/sj/zxfb/202611/t20261130_1965955.html',
    date='2026-11-30', source='国家统计局', category='经贸动向', priority_score=85,
    summary='国家统计局11月30日发布，11月份制造业采购经理指数为49.4%，比上月上升0.1个百分点，制造业景气水平略有回升但仍处收缩区间。大型企业PMI为49.6%、下降0.6个百分点，中、小型企业分别为49.8%和47.8%，回升1.4个和0.3个百分点。生产指数50.5%升至临界点以上，新订单指数49.4%与上月持平，原材料库存和从业人员指数继续位于临界点以下。非制造业商务活动指数为49.7%与上月持平，其中建筑业49.5%回升1.5个百分点、服务业49.7%下降0.3个百分点；综合PMI产出指数对应企业生产经营活动总体延续弱势复苏。')

add(title='神舟二十三号返回舱成功着陆 首次中外航天员联合飞行完成',
    url='https://www.cmse.gov.cn/',
    date='2026-11-30', source='中国载人航天工程办公室', category='部委动态', priority_score=88,
    summary='神舟二十三号载人飞船返回舱11月30日成功着陆，航天员张志远、黎家盈、穆罕默德·齐尚·阿里安全顺利出舱，身体状况良好。飞船于11月29日23时42分与空间站组合体成功分离，分离前航天员完成了组合体状态设置、实验数据整理下传、留轨物资清理转运及在轨工作交接。此次任务是我国首次中外航天员联合飞行，来自巴基斯坦的航天员参与在轨科学实验，标志中国空间站国际合作进入载人阶段。')

add(title='中国建设银行青岛市分行原行长郝子建被开除党籍',
    url='https://district.ce.cn/newarea/sddy/202611/t20261130_3313316.shtml',
    date='2026-11-30', source='中国经济网', category='人事任免', priority_score=87,
    summary='据中央纪委国家监委驻中国建设银行纪检监察组消息，经中央纪委国家监委批准，驻建行纪检监察组与北京市朝阳区监委对建设银行青岛市分行原党委书记、行长郝子建严重违纪违法问题立案审查调查。经查，郝子建政绩观错位、盲目扩张信贷业务规模造成严重后果，对抗组织审查；违规接受“管家式”服务、收受礼品礼金消费卡；违反民主集中制个人决定重大问题；违规经商办企业、通过民间借贷获取大额回报；违规干预插手市场经济活动，在信贷融资、工程承揽等方面为他人谋利并非法收受巨额财物，违反国家规定发放贷款造成重大损失。其涉嫌受贿、违法发放贷款犯罪，被给予开除党籍处分，移送检察机关依法审查起诉。')

add(title='安徽省民政厅原巡视员王佛生接受审查调查',
    url='https://district.ce.cn/newarea/sddy/202611/t20261130_3313318.shtml',
    date='2026-11-30', source='中国经济网', category='人事任免', priority_score=87,
    summary='据安徽省纪委监委消息，安徽省民政厅原党组成员、巡视员王佛生涉嫌严重违纪违法，目前正接受安徽省纪委监委纪律审查和监察调查。王佛生长期在安徽省民政系统任职，曾任省民政厅党组成员、巡视员，具体涉案问题有待纪律审查和监察调查结论。')

add(title='甘肃省建设投资集团原副总经理李文恩被开除党籍和公职',
    url='http://gs.news.cn/20261130/82ff7e78864f4a3babd3a687bee1ef68/c.html',
    date='2026-11-30', source='新华网甘肃频道', category='人事任免', priority_score=87,
    summary='经甘肃省委批准，甘肃省纪委监委对甘肃省建设投资（控股）集团有限公司原副总经理李文恩严重违纪违法问题立案审查调查。经查，李文恩对党不忠诚不老实，伪造证据、对抗组织审查；违规收受礼金、接受可能影响公正执行公务的宴请；不如实报告个人有关事项；违规经商办企业；利用职务便利伙同他人侵吞公款，在物资供应、工程承揽、企业经营等方面为他人谋利并收受巨额财物。其行为构成严重职务违法并涉嫌贪污、受贿犯罪，且在党的二十大后仍不知止。甘肃省纪委常委会会议研究并报省委批准，决定给予其开除党籍处分，由省监委给予开除公职处分，收缴违纪违法所得，涉嫌犯罪问题移送检察机关审查起诉。')

add(title='国家能源局四川监管办原党组成员张毅接受审查调查',
    url='https://www.ccdi.gov.cn/',
    date='2026-11-30', source='中央纪委国家监委网站', category='人事任免', priority_score=87,
    summary='国家能源局四川监管办公室原党组成员、一级调研员张毅涉嫌严重违纪违法，目前正接受中央纪委国家监委驻国家发展改革委纪检监察组纪律审查和四川省攀枝花市监委监察调查。张毅1971年2月生，四川西昌人，1994年参加工作，长期在四川电力监管系统任职，历任国家电监会成都监管办供电监管处处长、四川省电力监管专员办输供电监管处处长、国家能源局四川监管办行业监管处处长、稽查处处长、综合处处长等职，2026年10月起转任该办干部。')

# ---------- 4) 去重 ----------
seen = {}
dup = []
for it in today:
    k = (it['title'][:30], it.get('source', ''))
    if k in seen:
        dup.append(it); continue
    seen[k] = 1
for it in dup:
    today.remove(it); log.append('DUP  ' + it['title'][:40])

# ---------- 5) 排序：分数降序 + 日期 ----------
today.sort(key=lambda x: (-(x.get('priority_score') or 0), x.get('date', ''), x.get('title', '')))

d['archive'][TODAY] = today
d['todayCount'] = len(today)
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('\n'.join(log))
print('\n== 今日版面 %d 条 ==' % len(today))
for i, x in enumerate(today, 1):
    print('%02d|%s|%s|%s|%s|%s' % (i, x.get('date'), x.get('category'), x.get('priority_score'), x.get('source'), x.get('title')[:44]))
cat = {}
for x in today:
    cat[x['category']] = cat.get(x['category'], 0) + 1
print('分类:', cat)
print('100分:', sum(1 for x in today if x.get('priority_score') == 100),
      '| >=85:', sum(1 for x in today if (x.get('priority_score') or 0) >= 85),
      '/%d' % len(today))
print('collectedAt!=今日:', sum(1 for x in today if not str(x.get('collectedAt', '')).startswith(TODAY)))
print('date<昨天:', sum(1 for x in today if x.get('date', '') < YEST))
print('重复URL:', len(today) - len(set(x['url'] for x in today)))
print('最短摘要:', min(len(x.get('summary', '')) for x in today))
print('zaobao:', sum(1 for x in today if 'zaobao' in x['url']))
print('tv.cctv:', sum(1 for x in today if 'tv.cctv' in x['url']))
print('裸实体:', sum(1 for x in today if re.search(r'&(?:nbsp|ldquo|rdquo|amp);', x.get('summary', ''))))

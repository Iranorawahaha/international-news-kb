#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""国内看板 2026-12-04 LLM 质量后处理
- 删除：评论栏目/个人叙事/早报聚合/微观地方/台地方政治/重复事件
- 修正：分类、分数、摘要、失效URL（MFA 栏目壳页 → 真链）、HTML实体
- 补录：联播正片漏采 + 早报线索中已核验官方原文的条目
"""
import json, re, sys

P = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50/data/china-news.json'
D = json.load(open(P, encoding='utf-8'))
T = D['archive']['2026-12-04']

# ---------- 1. 删除清单（按 url 或 title 前缀） ----------
DEL_URLS = {
    # 「一见」评论栏目（个人专栏体，非硬新闻）；同事件已由 02/04/05 覆盖
    'http://paper.people.com.cn/rmrb/pc/content/202612/04/content_30194582.html',
    'https://news.cctv.com/2026/12/03/ARTIQL6s4obY14rDElUl1KvR261203.shtml',
    # 「学习·知行」栏目体
    'https://news.cctv.com/2026/12/03/ARTIXfz13avIHcGlPQkorSkB261203.shtml',
    # 「一见」子稿：推进"读懂中国"事业
    'https://news.cctv.com/2026/12/03/ARTIt7PyR5zxntW94zc8UlZj261203.shtml',
    # 翟隽会见驻华大使：低于部长级例行外事 + URL 为栏目壳页（404正文）
    'https://www.mfa.gov.cn/web/wjdt_674879/202612/t20261203_12072741.shtml',
    # 王毅会谈：zaobao 同事件已被人民日报权威版覆盖
    'https://www.zaobao.com/news/china/story20261203-10100578',
    # 台内政部贿选查办：台湾地方政治微观，按规则排除
    'https://www.zaobao.com/news/china/story20261203-10101887',
    # 金正恩访华表态：zaobao 同事件已由例行记者会（外交部权威版）覆盖
    'https://www.zaobao.com/news/china/story20261203-10099271',
    # 央视「8点见」早报聚合页（标题与内容不符，非单条新闻）
    'https://news.cctv.com/2026/12/03/ARTIXs6ZWIcm84j9IGPwDum5261203.shtml',
    # 新能源汽车满意度：行业协会测评数据，非部委动态且非重大
    'https://news.cctv.com/2026/12/03/ARTIMblNOxOEoALqGKMOqdFW261203.shtml',
    # 特殊教育大模型：产品发布软稿
    'https://news.cctv.com/2026/12/03/ARTIJNbZXhkMVT1JSxloMgD7261203.shtml',
    # 科创供应链白皮书：行业协会发布
    'https://news.cctv.com/2026/12/03/ARTIEl8DcsJHcvKDwazneybN261203.shtml',
    # 长江中游城市群税收数据：地方区域数据
    'https://news.cctv.com/2026/12/03/ARTIdRMVPsPPOblW1htrXJok261203.shtml',
    # 氢燃料电池汽车：行业进展综述，非政策/部委动态
    'https://news.cctv.com/2026/12/04/ARTIGARda3rUNEKtIRhd9gyh261204.shtml',
    # 港交所延长交易时段征询：香港市场技术性安排，属国际/金融线
    'https://www.zaobao.com/news/china/story20261203-10100164',
    # 比亚迪加大匈牙利投资：企业投资个案，AI/国际线
    'https://www.zaobao.com/news/china/story20261203-10099492',
    # 王毅同贝泰尔会谈：人民日报版与外交部真链条目跨信源重复（保留外交部权威版，含完整表态）
    'http://paper.people.com.cn/rmrb/pc/content/202612/04/content_30194573.html',
    # 「贯彻五中全会精神一线见闻」蹲点故事化报道（个人叙事体），非硬新闻
    'http://paper.people.com.cn/rmrb/pc/content/202612/04/content_30194568.html',
}

# ---------- 1b. 统一 collectedAt 为日期（脚本原为 "YYYY-MM-DD HH:MM:SS"） ----------
for a in T:
    if a.get('collectedAt'):
        a['collectedAt'] = str(a['collectedAt'])[:10]

# ---------- 1c. 跨信源同事件去重（同 title[:30] 归一） ----------
seen = {}
mark_del = []
for a in T:
    if a['url'] in DEL_URLS:
        continue
    key = a['title'][:30]
    if key in seen:
        mark_del.append(a['url'])
        print('同事件去重:', a['title'])
    else:
        seen[key] = a['url']
for u in mark_del:
    DEL_URLS.add(u)

kept = [a for a in T if a['url'] not in DEL_URLS]
deleted = [a['title'] for a in T if a['url'] in DEL_URLS]
print(f'删除 {len(deleted)} 条：')
for x in deleted:
    print('  -', x)

# ---------- 2. 修正 ----------
FIX = {
    # 联播首条：习近平复信“读懂中国之友”引发热烈反响 —— 补实质摘要
    'https://news.cctv.com/2026/12/03/ARTIv96YVg3F5KU7TkdgbjMG261203.shtml': dict(
        summary='习近平主席近日复信“读懂中国之友”，在出席2026年“读懂中国”国际会议的中外嘉宾中引发热烈反响。与会人士表示，复信体现了中方愿同各国携手同行、推动构建人类命运共同体的立场，将进一步凝聚思想共识、深化务实合作。2026年“读懂中国”国际会议12月2日至4日在北京举行，来自多国的政界、学界和工商界代表围绕中国式现代化与全球治理议题展开研讨。',
        priority_score=100,
    ),
    # 习近平谈非物质文化遗产：补实质摘要（原为 84 字摘录体）
    'https://news.cctv.com/2026/12/03/ARTIP2Z5Cfpn0lOxTT47pR5j261203.shtml': dict(
        summary='“非物质文化遗产是文明绵延赓续的重要见证，是人类文化多样性和创造力的生动体现。”习近平主席近年来在国内外多个重要场合阐述非遗保护传承的重要意义，强调要扎实做好非物质文化遗产的系统性保护，更好满足人民日益增长的精神文化需求，推进文化自信自强。我国目前已有44个项目列入联合国教科文组织非物质文化遗产名录名册，居世界第一；2026年“春节”等项目的保护实践持续推进，非遗与旅游、教育、乡村振兴深度融合。',
    ),
    # 王沪宁陪同金正恩访问天津
    'http://paper.people.com.cn/rmrb/pc/content/202612/04/content_30194566.html': dict(
        summary='12月2日至3日，朝鲜劳动党总书记、国务委员长金正恩在中共中央政治局常委、全国政协主席王沪宁陪同下访问天津。金正恩参观考察了天津市规划展览馆、天津港、古文化街和有关企业，听取天津经济社会发展及港口运营情况介绍。此访是金正恩访华行程的组成部分，中朝两党两国最高领导人此前在北京举行会谈，就双边关系作出顶层设计和战略指引。',
        category='高层动态', priority_score=95, is_summit_level=False,
    ),
    # 中央军委选人用人措施：摘要过短，补实质
    'https://news.cctv.com/2026/12/03/ARTIAo5X9OcFcfmBRhY3FiQC261203.shtml': dict(
        summary='中央军委日前印发《关于加强和改进选人用人工作的若干措施》，围绕加强和改进军队选人用人工作，突出政治引领、坚持体系施策、注重务实管用，从立牢根本遵循、改进考核工作、规范晋升任用、正规交流秩序、强化监督制约等方面提出一系列举措，旨在进一步提高选人用人质量、纯正选人用人风气。',
    ),
    # 彭清华会谈：补实质
    'http://paper.people.com.cn/rmrb/pc/content/202612/04/content_30194579.html': dict(
        summary='全国人大常委会副委员长彭清华12月3日在北京同俄罗斯国家杜马副主席巴巴科夫举行会谈。双方表示要落实两国元首重要共识，发挥好中俄议会合作委员会联合工作组作用，加强立法经验交流，更好服务两国立法机构战略协作，为双边关系发展提供法律和制度保障。',
    ),
    # 王小洪会见四国客人：补实质
    'https://www.gov.cn/yaowen/liebiao/202612/content_7087920.htm': dict(
        summary='国务委员、公安部部长王小洪12月3日在香港分别会见出席国际刑警组织第94届全体大会的克罗地亚警察总局局长米利纳、卡塔尔内政部助理次大臣纳伊夫、摩洛哥国家安全总局兼国土监察总局局长哈穆奇、奥地利联邦刑警总局局长霍尔泽。王小洪表示，中方愿同各方深化执法安全合作，共同应对跨国犯罪、电信网络诈骗等非传统安全挑战，维护地区和全球安全稳定。',
    ),
    # 权威访谈栏目体：问答式方法论采访，非重要会议 → 政策发布档
    'http://paper.people.com.cn/rmrb/pc/content/202612/04/content_30194584.html': dict(
        title='最高法有关负责人就持之以恒推进全面从严管党治院答记者问',
        category='政策发布', priority_score=80,
        summary='围绕党的二十届五中全会审议通过的《中共中央关于持之以恒推进全面从严治党若干重大问题的决定》，最高人民法院有关负责人就推进全面从严管党治院答记者问。负责人表示，《决定》将“增强共产党人的党性”作为持之以恒推进全面从严治党的战略任务和重大举措的第一部分，人民法院要把党性要求融入审判执行工作全过程，坚持全面从严治党与审判工作同谋划同部署，通过强化政治建设、纪律建设和作风建设，确保司法权依法公正行使。',
    ),
    # 王毅同贝泰尔会谈：补实质（与外交部真链条目重复 → 保留外交部权威版，本条删除）
    'http://paper.people.com.cn/rmrb/pc/content/202612/04/content_30194573.html': dict(
        summary='中共中央政治局委员、外交部长王毅12月3日在北京同卢森堡副首相兼外交大臣贝泰尔会谈。王毅表示，中卢共同走出了一条不同国情、不同大小国家互利共赢、和谐相处的成功道路，中方愿同卢方以明年两国建交55周年为契机，深化航空物流、绿色产业、人工智能等领域合作，推动中卢关系迈上新台阶。王毅强调，中欧关系的定位是伙伴而不是对手，双方应相互尊重、开放合作、共同发展、彼此成就。贝泰尔表示，卢方坚定奉行一个中国政策，愿推动欧中加强对话、增进信任。',
    ),
    # 制造业集群：取消「勇毅前行开新局」栏目体，改写为事实标题
    'https://news.cctv.com/2026/12/03/ARTIKqNrq34jZxxDKuijzQup261203.shtml': dict(
        title='我国加快打造先进制造业集群 拓展中国制造新优势',
        summary='今年以来，我国加快打造具有国际竞争力的先进制造业集群，把分散的单点优势汇聚成体系新动能。工业和信息化部数据显示，国家级先进制造业集群已达80个，覆盖新一代信息技术、高端装备、新材料、生物医药等重点领域，集群内规上企业研发投入强度高于全国工业平均水平。各地通过跨区域协同、产业链上下游联合攻关，推动集群从“物理集聚”向“化学融合”转变。',
        category='经贸动向', priority_score=72,
    ),
    # 服务贸易：mofcom 条目补实质摘要（1-10月服贸数据）
    'https://www.mofcom.gov.cn/xwfb/sjfzrfb/art/2026/art_7c028d8e3fd349d6b1a8d91ca3cfc0d5.html': dict(
        summary='商务部服贸司负责人12月3日介绍2026年1—10月服务贸易发展情况：我国服务进出口总额63993.9亿元，同比增长8.7%。其中出口25217.7亿元，增长14%；进口38776.2亿元，增长5.5%。服务贸易逆差13558.5亿元，同比缩小1086.6亿元。运输服务成为我国服务进出口规模第二大领域，知识密集型服务贸易保持较快增长。',
    ),
    # 电子信息制造业：补实质
    'https://news.cctv.com/2026/12/03/ARTIS77Quu0n9O8D291cbmwY261203.shtml': dict(
        summary='工业和信息化部数据显示，2026年1—10月我国规模以上电子信息制造业增加值同比增长较快，营业收入同比增长21.4%，出口延续增长态势，效益高位趋稳向好，投资增速持续加快。智能手机、集成电路、新型显示等主要产品产量保持增长，行业整体发展态势良好。',
    ),
    # 基础教育意见：补改革要点
    'https://news.cctv.com/2026/12/03/ARTIo6uV80t4YgxCS6b4oqxg261203.shtml': dict(
        summary='中共中央办公厅、国务院办公厅12月2日发布《关于深入推进基础教育高质量发展的意见》，这是新中国成立以来首个以党中央、国务院名义对基础教育改革发展作出的系统性制度安排。《意见》提出探索延长义务教育年限、扩大公办学位供给、全面推行中小学校领导人员和教师交流轮岗，并从课程教学改革、教师队伍建设、办学条件保障等方面作出部署。',
    ),
}

for a in kept:
    f = FIX.get(a['url'])
    if f:
        a.update(f)
        # 清理 HTML 实体
        for k in ('title', 'summary'):
            if isinstance(a.get(k), str):
                a[k] = a[k].replace('&nbsp;', ' ').replace('&amp;nbsp;', ' ')
                a[k] = re.sub(r'\s{2,}', ' ', a[k]).strip()

# 清理所有保留条目的裸实体
for a in kept:
    for k in ('title', 'summary'):
        if isinstance(a.get(k), str):
            a[k] = a[k].replace('&nbsp;', ' ').replace('&amp;nbsp;', ' ')
            a[k] = re.sub(r'\s{2,}', ' ', a[k]).strip()

# 例行记者会 URL 修正（栏目壳页 → 真链）+ 补摘要
FIX_URL = {
    'https://www.mfa.gov.cn/web/wjdt_674879/202612/t20261203_12072584.shtml':
        'https://www.mfa.gov.cn/fyrbt_673021/202612/t20261203_12072584.shtml',
}
for a in kept:
    if a['url'] in FIX_URL:
        a['url'] = FIX_URL[a['url']]
        a['title'] = '外交部发言人毛宁就中老铁路五周年、东海战备巡航、美国众议院拟禁中国汽车等答记者问'
        a['category'] = '部委动态'
        a['priority_score'] = 85
        a['summary'] = ('外交部发言人毛宁12月3日主持例行记者会，就多项议题答问。中老铁路通车五周年，毛宁介绍全线累计发送旅客超8200万人次、'
                        '运输货物超9600万吨，辐射泰国、越南、马来西亚等25个国家和地区，为老挝创造直接和间接就业岗位11万余个。'
                        '针对东部战区位东海相关空域开展战备巡航，毛宁表示这是对日方近期一系列侵权挑衅活动的必要回应，中方已提出交涉，'
                        '日方应立即停止一切侵权挑衅举动。就美国众议院下周拟投票禁止中国汽车输美，毛宁指出保护主义只会损害美国企业和消费者利益，'
                        '希望美方尊重市场规律、停止将经贸问题政治化。毛宁还就金正恩访华、英伟达芯片转运、尼日利亚对中国商户调查等答问。')

# ---------- 3. 补录 ----------
def mk(title, url, date, source, category, score, summary, summit=False, collected=None):
    return dict(title=title, url=url, date=date, source=source, category=category,
                priority_score=score, is_summit_level=summit, summary=summary,
                collectedAt=collected or '2026-12-04')

ADD = [
    mk('《二十大以来重要文献选编》中册出版发行',
       'https://www.gov.cn/yaowen/liebiao/202612/content_7087934.htm', '2026-12-03',
       '中国政府网·要闻', '元首动态', 100,
       '经中共中央批准，中共中央党史和文献研究院编辑的《二十大以来重要文献选编》中册已由中央文献出版社出版，即日起在全国发行。'
       '该书收入自2024年3月十四届全国人大二次会议后至2025年10月党的二十届四中全会期间的重要文献共86篇、约53万字，'
       '其中习近平总书记文稿41篇、其他中央领导同志文稿15篇、中共中央和全国人大国务院全国政协中央军委有关文献30篇，'
       '有16篇为首次公开发表。', summit=True),
    mk('王毅同卢森堡副首相兼外交大臣贝泰尔会谈',
       'https://www.mfa.gov.cn/wjbzhd/202612/t20261203_12072531.shtml', '2026-12-03',
       '外交部', '高层动态', 95,
       '中共中央政治局委员、外交部长王毅12月3日在北京同卢森堡副首相兼外交大臣贝泰尔会谈。王毅表示，中卢共同走出了一条不同国情、'
       '不同大小国家互利共赢的成功道路，“空中丝绸之路”已成为中欧互联互通亮丽品牌，中方愿同卢方以明年建交55周年为契机，'
       '深化航空物流、绿色产业、人工智能等领域合作。王毅强调，中欧关系的定位是伙伴而不是对手。贝泰尔表示，卢方坚定奉行一个中国政策，'
       '愿深化航空物流、人工智能等领域交流合作，作为欧盟创始成员国推动欧中加强对话、增进信任。'),
    mk('国家发展改革委向民营企业公开推介46个农业、基础设施领域投资项目',
       'https://www.ndrc.gov.cn/fzggw/jgsj/myj/myjjfzj/202612/t20261203_1409250.html', '2026-12-03',
       '国家发改委', '经贸动向', 85,
       '国家发展改革委民营局近日召开民营企业和行业协会座谈会，围绕民营企业投资意向集中推介第四批投资项目。'
       '本次共推介项目46个，涉及农业、水利、市政设施、交通运输、能源等类型，预计总投资901亿元，计划引入民间资本88亿元，'
       '支持民营企业通过独资、控股、参股、债权、特许经营等多种方式参与。下一步将建立项目“储备—推介—调度—服务—落地”闭环工作机制。'),
    mk('国家卫生健康委印发《优生优育服务规范》 孕前检查服务扩至城乡居民',
       'https://www.nhc.gov.cn/fys/c100078/202612/6fb52f270ef24be99ae6a5c48e1f3b95.shtml', '2026-12-03',
       '国家卫生健康委', '政策发布', 80,
       '国家卫生健康委印发《优生优育服务规范》（国卫妇幼函〔2026〕238号），将国家免费孕前优生健康检查、增补叶酸预防神经管缺陷、'
       '地中海贫血防控、贫困地区新生儿疾病筛查4个出生缺陷防治项目优化整合为优生优育服务项目。孕前检查、增补叶酸服务对象由农村人口'
       '扩展到城乡居民，新生儿疾病筛查以乡村振兴重点帮扶县及西藏、新疆为重点。规范明确孕前检查目标人群覆盖率≥80%、'
       '新生儿遗传代谢病筛查率≥98%等6项工作指标。'),
    mk('民政部部署“助扶万家”专项行动 七项任务保障困难群众温暖过冬',
       'https://www.mca.gov.cn/n152/n165/c1662004999980015209/content.html', '2026-12-03',
       '民政部', '政策发布', 80,
       '民政部办公厅印发《关于开展“助扶万家”专项行动进一步做好岁末年初困难群众兜底保障工作的通知》（民办函〔2026〕69号），'
       '决定即日起至2027年3月15日在全国开展专项行动，明确七项重点任务：集中开展走访探视、协助排查风险隐患、因地制宜开展取暖救助、'
       '针对性开展服务类社会救助、充分用好临时救助政策、统筹做好救助金及价格补贴发放、畅通社会救助服务热线。'
       '通知要求元旦春节前夕可提前发放救助金或增发一次性生活补贴，确保遇困群众“求助有应、受助及时”。'),
    mk('北京交通大学原党委副书记、校长余祖俊主动投案接受审查调查',
       'https://ysxw.cctv.cn/article.html?toc_style_id=feeds_default&item_id=17005772537785801427&channelId=1119', '2026-12-03',
       '央视新闻', '人事任免', 87,
       '据中央纪委国家监委驻教育部纪检监察组、河南省纪委监委消息：北京交通大学原党委副书记、校长余祖俊涉嫌严重违纪违法，'
       '主动投案，目前正接受中央纪委国家监委驻教育部纪检监察组纪律审查和河南省许昌市监委监察调查。'
       '余祖俊长期在北京交通大学任教任职，曾任该校校长、党委副书记。'),
    mk('国务院国资委启动“十五五”中央企业创新联合体升级行动 新建第四批9个',
       'https://ysxw.cctv.cn/article.html?toc_style_id=feeds_default&item_id=16759981322521685135&channelId=1215', '2026-12-02',
       '央视新闻', '经贸动向', 85,
       '国务院国资委12月2日启动“十五五”中央企业创新联合体升级行动，锚定2030年总体建设目标，从升级功能作用、协作模式、管理体系'
       '三方面推动全面升级。启动会上聚焦机器人、低空经济、量子科技等领域新建第四批9个中央企业创新联合体。'
       '2019年以来，国资委已分四批组织27家中央企业在信息、能源、材料、制造、绿色、空间等重点领域牵头建设32个创新联合体，'
       '带动1200余家创新主体，布局1600余项重点任务。'),
    mk('中国人民银行将开展8000亿元买断式逆回购 三个月期加量续作净投放3000亿元',
       'https://www.news.cn/fortune/20261203/f2a16a29da2f4b7f92f119e75c598cc2/c.html', '2026-12-03',
       '新华社', '经贸动向', 85,
       '中国人民银行12月3日发布消息，为保持银行体系流动性充裕，将于12月4日以固定数量、利率招标、多重价位中标方式'
       '开展8000亿元买断式逆回购操作，期限3个月（91天），到期日为2027年3月5日。12月有5000亿元同期限品种到期，'
       '本次为加量续作、净投放3000亿元，而11月为缩量续作2000亿元。当日央行还以固定利率、数量招标方式开展4510亿元隔夜逆回购，'
       '操作利率1.25%。'),
    mk('中国疾控中心：南北方流感病毒检测阳性率继续上升 甲型H1N1占比73.8%',
       'https://news.cctv.com/2026/12/04/ARTIkfu2G5DaD2cboaszMcs9261204.shtml', '2026-12-03',
       '央视新闻', '部委动态', 85,
       '中国疾控中心12月3日发布的11月23日至29日全国急性呼吸道传染病哨点监测显示，南、北方省份流感病毒检测阳性率继续上升，'
       '全国流感活动整体处于中流行水平。检出阳性样本中甲型H1N1占比73.8%，甲型H3N2占6.4%，乙型Victoria系占19.8%。'
       '疾控部门表示检出均为已知常见病原体，未发现未知病原体及其导致的新发传染病。当前三种毒株同时活跃，'
       '老年人、儿童、孕妇及有基础疾病人群为重点防控对象。'),
]

# 去重保护：若 URL 已存在则跳过
exist = {a['url'] for a in kept}
for a in ADD:
    if a['url'] in exist:
        print('skip dup add:', a['title'])
        continue
    kept.append(a)

# ---------- 4. 排序 ----------
kept.sort(key=lambda a: (-a['priority_score'], a['date']), reverse=False)

# ---------- 5. 回写 ----------
D['archive']['2026-12-04'] = kept
D['todayCount'] = len(kept)
D['today'] = '2026-12-04'
D['lastUpdated'] = '2026-12-04 09:30'
D['stats']['totalArticles'] = sum(len(v) for v in D['archive'].values())
D['stats']['dateCount'] = len(D['archive'])
D['stats']['latestDate'] = max(D['archive'].keys())
D['stats']['summitCount'] = sum(1 for v in D['archive'].values() for a in v if a.get('priority_score') == 100)
D['dates'] = sorted(D['archive'].keys(), reverse=True)

json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- 6. 自检 ----------
print('\n=== 自检 ===')
print('今日条目:', len(kept))
from collections import Counter
print('分类:', dict(Counter(a['category'] for a in kept)))
print('分数分布:', dict(sorted(Counter(a['priority_score'] for a in kept).items(), reverse=True)))
hi = sum(1 for a in kept if a['priority_score'] >= 85)
print(f'≥85 高重要: {hi}/{len(kept)} = {hi*100//len(kept)}%')
print('100分:', sum(1 for a in kept if a['priority_score'] == 100))
urls = [a['url'] for a in kept]
print('重复URL:', len(urls) - len(set(urls)))
print('collectedAt≠12-04:', [a['title'][:20] for a in kept if str(a.get('collectedAt'))[:10] != '2026-12-04'])
print('date<12-03:', [a['title'][:20] for a in kept if a['date'] < '2026-12-03'])
print('缺字段:', [a['title'][:20] for a in kept if not all(a.get(k) for k in ('title','source','date','url','category','summary'))])
print('短标题(<8):', [a['title'] for a in kept if len(a['title']) < 8])
print('裸实体:', [a['title'][:15] for a in kept if '&nbsp;' in (a['summary'] or '') or '&amp;' in (a['summary'] or '')])
print('最短摘要字数:', min(len(a['summary']) for a in kept))
print('zaobao 剩余:', [a['title'][:30] for a in kept if 'zaobao' in a['url']])
print('-- 明细 --')
for a in kept:
    print(f"{a['priority_score']}|{a['category']}|{a['date']}|{a['source']}|{a['title']}")

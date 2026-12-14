#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 期国际池构建（RSS 经代理采集，人工撰写双语标题与摘要，事实来自真实 RSS item）"""
import json, os, shutil

BASE = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50'
POOL = f'{BASE}/data/news-webfetch.json'
COL = '2026-12-14 09:30:00'

def A(id_, zh, en, summary, src, cat, url, score, date, summit=False):
    return {
        'id': id_, 'title': zh, 'title_zh': zh, 'title_en': en,
        'summary': summary, 'summary_zh': summary,
        'source': src, 'category': cat, 'keywords': [], 'url': url,
        'priority_score': score, 'is_summit_level': summit, 'date': date,
        'collectedAt': COL, 'collection_method': 'webfetch',
    }

arts = [
    # ============ 中美博弈 / 习特会 / G20 ============
    A('wf1214_01',
      '习近平抵达迈阿密出席G20峰会，习特会定于周一举行',
      'Xi arrives in Miami for G20 as Trump-Xi meeting set for Monday',
      '中国国家主席习近平抵达美国迈阿密，出席二十国集团（G20）领导人第二十一次峰会，并与美国总统特朗普定于周一举行会晤，这将是两国元首年内第四次面对面会晤。彭博社报道，习近平抵达数小时后即展开首轮外交活动，与欧盟领导人及德国总理默茨会谈，特朗普则在佛罗里达等候与包括法国、意大利领导人在内的多国会面。此次 G20 在特朗普的迈阿密高尔夫度假村举行，中美经贸、AI 芯片、核军控与地区安全议题成为焦点。（彭博社）',
      '彭博社', '中美博弈',
      'https://www.bloomberg.com/news/articles/2026-12-14/xi-holds-talks-with-eu-chiefs-as-brussels-toughens-trade-stance',
      96, '2026-12-14', True),

    A('wf1214_02',
      '特朗普对习特会前贸易休战延期问题避而不答，称习近平是"伟大领袖"',
      'Trump sidesteps question on China trade truce as Xi arrives in Miami for G20',
      '南华早报 12 月 14 日报道，美国总统特朗普周日被问及习近平是否已亲自同意延长脆弱的美中贸易休战时避而不答，只称"我们关系很好"。特朗普在南佛罗里达对记者表示，习近平是"伟大领袖"，两人将举行会晤。此前一天，路透社报道贸易休战原定 2027 年 1 月到期。分析认为，特朗普的表态回避了休战延长的具体承诺，为周一会晤保留谈判空间，市场对实质性突破预期偏低。（南华早报）',
      '南华早报', '中美博弈',
      'https://www.scmp.com/news/us/article/3377911/xi-jinping-lands-miami-g20-fourth-trump-meeting-takes-centre-stage',
      94, '2026-12-14', True),

    A('wf1214_03',
      'G20或2008年来首次无联合声明，中国与新兴经济体抵制美国贸易草案',
      'G20 risks first summit without joint declaration as China, developing nations defy the US',
      '南华早报 12 月 14 日援引知情人士报道，由于中国、巴西等发展中经济体抵制美国起草的贸易文本，G20 领导人峰会可能自 2008 年以来首次未能发表联合声明。报道称，美方草案意在放松世界贸易组织核心规则，巴西已就能源章节提出正式反对，谈判在峰会开幕前一天仍在僵持。这一分歧凸显东道主美国与新兴经济体在全球贸易治理方向上的深刻裂痕，为本届峰会成果蒙上阴影。（南华早报）',
      '南华早报', '中美博弈',
      'https://www.scmp.com/news/china/diplomacy/article/3377924/g20-risks-first-summit-without-joint-declaration-china-developing-nations-defy-us',
      92, '2026-12-14'),

    A('wf1214_04',
      '稀土短缺抬升习特会赌注：部分金属价格涨逾百倍，威胁英伟达芯片生产',
      'Rare Earth Shortages Raise the Stakes for Trump’s Meeting With Xi',
      '《纽约时报》12 月 14 日报道，部分稀土金属价格已飙升至中国国内价格的 100 倍以上，供应中断可能威胁英伟达先进芯片的生产。报道指出，稀土是半导体、电机与国防装备的关键原料，中国在全球供应链中占据主导地位。在特朗普与习近平于 G20 场边会晤之际，稀土供应成为美方寻求谈判的关键筹码之一，凸显两国在科技与产业链竞争中的相互依赖与博弈。（纽约时报）',
      '纽约时报', '中美博弈',
      'https://www.nytimes.com/2026/12/13/business/china-us-rare-earths.html',
      92, '2026-12-14'),

    A('wf1214_05',
      '报道：G20习特会难有经贸突破，企业关注产能过剩与关税波动',
      'US-China trade breakthrough ‘unlikely’ at G20 meeting between Xi and Trump, companies say',
      '南华早报 12 月 14 日报道，全球企业与商业专家密切关注本周 G20 及习特场边会晤，但普遍预计在中国产能过剩、美中脱钩威胁以及科技与关税波动等主要关切上难有进展。一位企业高管表示，G20 这类会议很少对基层企业产生即时而持久的影响。分析认为，市场对此次元首会晤的定位更多是稳定关系、管控分歧，而非达成实质性经贸协议。（南华早报）',
      '南华早报', '中美博弈',
      'https://www.scmp.com/news/china/diplomacy/article/3377919/us-china-trade-breakthrough-unlikely-g20-meeting-between-xi-and-trump-companies-say',
      90, '2026-12-14'),

    A('wf1214_06',
      '纽约时报：G20前中美在核军控问题上分歧加剧',
      'Trump and China at Odds Over Nuclear Arms Control Ahead of G20',
      '《纽约时报》12 月 14 日报道，特朗普在迈阿密 G20 期间再次与习近平会晤，试图遏制中国核武库扩张，但新证据显示中国正加速核力量建设。报道称，两国在核军控议题上立场对立：美方希望将中国纳入军控谈判，中方则坚持核力量规模与美俄不在同一量级。这一分歧成为习特会前又一棘手议题，为会晤成果增添不确定性。（纽约时报）',
      '纽约时报', '中美博弈',
      'https://www.nytimes.com/2026/12/13/us/politics/trump-xi-china-denuclearization.html',
      90, '2026-12-14'),

    A('wf1214_07',
      '纽约时报：习特会将讨论在美被扣学者，美方同时逮捕中国科学家',
      'Trump Is Expected to Push Xi on Detained U.S. Scholars, as U.S. Arrests Chinese Scientists',
      '《纽约时报》12 月 13 日报道，特朗普与习近平周一在迈阿密 G20 会晤时，预计将讨论在美被扣留的美国学者问题，与此同时美国也逮捕了多名中国科学家。报道称，两国一方面争相招揽对方科研人才，另一方面又以有时看似牵强的指控逮捕学者，学术交流政治化趋势加剧。人才与学术问题成为中美关系中的新摩擦点。（纽约时报）',
      '纽约时报', '中美博弈',
      'https://www.nytimes.com/2026/12/13/science/trump-xi-detained-academics.html',
      88, '2026-12-13'),

    # ============ 中欧 / 盟友 ============
    A('wf1214_08',
      '习近平向欧盟领导人承诺贸易"动态平衡"，警告勿"去中国化"',
      'China commits to ‘dynamic balance’ in trade, Xi Jinping tells EU leaders on G20 sidelines',
      '南华早报与金融时报 12 月 14 日报道，习近平在 G20 场边向欧盟委员会主席冯德莱恩与欧洲理事会主席科斯塔表示，中国致力于在对欧贸易中保持"动态平衡"，并将中国定位为可帮助欧洲解决挑战的"同行者"。他同时警告欧盟不应推行"去中国化"贸易政策，并罕见承认中欧存在贸易"不平衡"。在会见德国总理默茨时，习近平呼吁柏林推动欧盟与北京朝"更高水平、更高质量平衡"方向合作。（南华早报）',
      '南华早报', '中欧与盟友',
      'https://www.scmp.com/news/china/diplomacy/article/3377946/china-commits-dynamic-balance-trade-xi-jinping-tells-eu-leaders-g20-sidelines',
      93, '2026-12-14'),

    A('wf1214_09',
      '中国解除对德国ASML供应链企业辛德豪瑟的贸易限制',
      'China Lifts Sanctions on German Company in ASML Supply Chain',
      '彭博社 12 月 14 日报道，中国解除了对德国辛德豪瑟材料公司（Sindlhauser Materials）的贸易限制，该公司是光刻机巨头阿斯麦（ASML）供应链上的一家中小企业。此举被视为中欧关系缓和的迹象，与习近平在 G20 期间对欧盟释放的合作姿态相呼应。此前中方将该公司列入出口管制管控名单，此次移除显示北京在经贸摩擦中采取选择性缓和策略。（彭博社）',
      '彭博社', '中欧与盟友',
      'https://www.bloomberg.com/news/articles/2026-12-14/china-lifts-sanctions-german-company-sindlhauser-materials-asml-supply-chain',
      90, '2026-12-14'),

    # ============ AI / 科技博弈 ============
    A('wf1214_10',
      '美中AI对话陷入停滞，芯片规则与英伟达丑闻令谈判复杂化',
      'US-China AI dialogue stalled ahead of Xi-Trump meeting in Miami',
      '金融时报 12 月 13 日报道，在习特会于迈阿密举行前，美中人工智能对话陷入停滞。报道指出，华盛顿对芯片获取的规则限制以及英伟达丑闻，正在使两国 AI 议题谈判复杂化。美方以国家安全为由收紧对华芯片出口，中方则要求美方取消限制，双方在 AI 治理与科技竞争上的分歧短期内难以弥合，为习特会增添技术博弈层面的不确定性。（金融时报）',
      '金融时报', 'AI与科技',
      'https://www.ft.com/content/4c3e92a9-8373-4b33-b30b-1f974cab3d06',
      92, '2026-12-13'),

    A('wf1214_11',
      '英伟达事件成欧洲对美中关系"游戏规则改变者"',
      'Nvidia Saga Is a ‘Game Changer’ for Europe’s Ties to the U.S. and China',
      '《纽约时报》12 月 14 日报道，欧洲长期处于超级大国科技争霸的中间地带，如今随着美国监管松懈证据浮现、英伟达芯片转运丑闻发酵，欧洲正重新权衡自身利益。报道称，这一事件改变了欧洲与美国、中国关系的计算方式，凸显欧洲在半导体供应链（如 ASML）中的关键地位，以及在中美科技脱钩中被迫选边的压力。（纽约时报）',
      '纽约时报', 'AI与科技',
      'https://www.nytimes.com/2026/12/10/business/nvidia-europe-asml-us.html',
      90, '2026-12-14'),

    A('wf1214_12',
      '美商务部长卢特尼克因英伟达丑闻遭国会两党质疑',
      'US commerce secretary faces mounting scrutiny in Nvidia scandal: ‘All roads lead to Lutnick’',
      '《卫报》12 月 14 日报道，美国商务部长霍华德·卢特尼克因被指允许先进 AI 芯片流入中国，正面临包括共和党在内的国会议员日益加剧的质疑。他预计周四在参议院银行委员会作证时遭到两党激烈质询。报道称，随着英伟达芯片转运案发酵，国会把调查矛头指向商务部审批环节，"所有线索都指向卢特尼克"。（卫报）',
      '卫报', 'AI与科技',
      'https://www.theguardian.com/us-news/2026/dec/13/nvidia-scandal-howard-lutnick',
      89, '2026-12-14'),

    A('wf1214_13',
      '美贸易代表：不会因中国威胁在芯片管制上让步',
      'US Won’t Bow to China Threats Over Chip Curbs, Trade Chief Says',
      '彭博社 12 月 14 日报道，特朗普首席贸易官员驳斥了中国针对更严格芯片出口管制的报复威胁，坚称美国不会为稳定对华关系而牺牲国家安全。此前中国将德国企业移出出口管制名单被视为缓和信号，但美方在 G20 前夕重申对技术出口的强硬立场，显示科技管制仍是中美博弈的核心议题之一。（彭博社）',
      '彭博社', 'AI与科技',
      'https://www.bloomberg.com/news/articles/2026-12-13/us-won-t-bow-to-china-threats-over-chip-curbs-trade-chief-says',
      89, '2026-12-14'),

    A('wf1214_14',
      '以芯片作抵押的AI债务交易规模突破2000亿美元',
      'Chip-backed AI debt deals surpass $200bn',
      '金融时报 12 月 14 日报道，以芯片为抵押的人工智能债务交易规模已突破 2000 亿美元，这一新兴资产类别预计未来数年将超过数据中心债务。报道警告，随着 AI 芯片技术迭代加速，贷款方可能面临芯片贬值的风险敞口。这一数字反映了 AI 基础设施投资的融资热潮，也凸显其中的金融风险。（金融时报）',
      '金融时报', 'AI与科技',
      'https://www.ft.com/content/f8922b91-410c-4b73-beb6-da307d53bbb7',
      88, '2026-12-14'),

    A('wf1214_15',
      'Anthropic首席执行官：美国必须在AI领域超越中国',
      'Anthropic’s Amodei Says US Must Overtake China on AI',
      '彭博社 12 月 14 日报道，Anthropic 联合创始人兼首席执行官达里奥·阿莫迪在哥伦比亚广播公司《60分钟》节目中表示，美国必须在人工智能领域保持对中国的领先优势。他称，威权政权可能利用 AI 技术进行黑客攻击、大规模监控与军事支配。这一表态与多家美国 AI 企业高管近期渲染对华技术竞争的论调一致。（彭博社）',
      '彭博社', 'AI与科技',
      'https://www.bloomberg.com/news/videos/2026-12-14/anthropic-s-amodei-says-us-must-overtake-china-on-ai-video',
      88, '2026-12-14'),

    A('wf1214_16',
      'BBC：Anthropic掌门人称"我们并不清楚"AI模型如何运作',
      'Anthropic boss says ‘we don’t know how’ AI models work',
      '英国广播公司 12 月 14 日报道，Anthropic 首席执行官阿莫迪在接受 CBS 采访时表示，业界"并不真正清楚"AI 模型是如何运作的，称开发 AI"更像是培育植物，而非设计桥梁"。这番话凸显头部 AI 企业对模型内部机制认知的局限，也引发对 AI 安全与可控性的讨论。（BBC）',
      'BBC', 'AI与科技',
      'https://www.bbc.co.uk/news/articles/cr0qjxl5dkwdo',
      88, '2026-12-14'),

    A('wf1214_17',
      '彭博社：AI崩盘风险引起习近平关注，中美对AI态度迥异',
      'AI Crash Risk Gets Xi’s Attention as China Faces Off With US',
      '彭博社 12 月 13 日报道，尽管经历市场抛售、丑闻与选民对数据中心的反弹，特朗普对 AI 的信心始终未动摇；而在中国，领导层传递的信息截然不同——警惕 AI 可能出错的地方。报道称，AI 泡沫与崩盘风险已引起习近平关注，显示中美两国在 AI 发展路径与风险认知上的明显差异。（彭博社）',
      '彭博社', 'AI与科技',
      'https://www.bloomberg.com/news/articles/2026-12-13/ai-bust-threat-gets-xi-s-attention-as-china-faces-off-against-us',
      88, '2026-12-13'),

    A('wf1214_18',
      '微软总裁敦促美国国会加快AI监管立法',
      'Microsoft President Calls on Congress to Move Faster on AI Rules',
      '彭博社 12 月 14 日报道，微软总裁布拉德·史密斯呼吁即将上台的民主党主导国会加快人工智能监管步伐，称需要法律护栏才能让美国人相信 AI 可以成为向善的力量。这一表态来自主要科技企业，反映行业对 AI 治理框架的需求，也与美国 AI 企业高管近期在中美技术竞争语境下的表态形成呼应。（彭博社）',
      '彭博社', 'AI与科技',
      'https://www.bloomberg.com/news/articles/2026-12-13/microsoft-president-calls-on-congress-to-move-faster-on-ai-rules',
      87, '2026-12-14'),

    # ============ 台海 / 安全 ============
    A('wf1214_19',
      '台湾将美方军事顾问预算增加近四倍，全年嵌入五角大楼专长',
      'Taiwan quadruples US advisory budget to embed Pentagon expertise year-round',
      '南华早报 12 月 13 日报道，根据一项新协议，台湾将把美国军事顾问预算增加近四倍，扩大美方对其军事规划与指挥体系的参与。台湾防务部门披露的这份合同金额约 9394 万新台币（约 284 万美元），预计将把美军顾问的角色从短期演习评估扩展至全年参与作战规划、军事训练与战备。这被视为在大陆军事压力下，台美军事合作更趋紧密的信号。（南华早报）',
      '南华早报', '台海与安全',
      'https://www.scmp.com/news/china/military/article/3377892/taiwan-quadruples-us-advisory-budget-embed-pentagon-expertise-year-round',
      90, '2026-12-13'),

    A('wf1214_20',
      '北京召见通用等美国车企，反对美法案禁售中国汽车与技术',
      'Beijing summons US carmakers over bill to ban Chinese cars, tech',
      '南华早报 12 月 13 日报道，中国召见通用汽车等美国车企代表，就美国拟议立法禁止中国相关车辆进入美国市场表达强烈反对。外交部发言人周六表示，中方强烈反对《2026年联网汽车安全法案》，并已与相关企业会谈，敦促其帮助维护全球产业链稳定。分析人士称，此举被视为对双边经贸关系的"口头警告"。（南华早报）',
      '南华早报', '经贸摩擦',
      'https://www.scmp.com/economy/article/3377895/beijing-summons-us-carmakers-support-bill-ban-chinese-cars-tech',
      88, '2026-12-13'),

    # ============ 全球多边 / 美国内政 ============
    A('wf1214_21',
      '万斯称"全球化时代已经结束"，为美国主办G20定调',
      '‘Globalism is over’, Vance says as vice-president sets tone for US hosting G20',
      '南华早报 12 月 13 日报道，美国副总统万斯周六在商业圆桌会议上对商界领袖宣称"全球化时代已经结束"，为华盛顿在全球最大经济体齐聚迈阿密 G20 前的经济优先事项定下强硬基调。他表示"我们正处于一个新的经济时代、新的经济范式"。这一表态凸显本届美国政府的保护主义倾向。（南华早报）',
      '南华早报', '全球多边',
      'https://www.scmp.com/news/us/politics/article/3377859/globalism-over-vance-says-vice-president-sets-tone-us-hosting-g20',
      88, '2026-12-13'),

    A('wf1214_22',
      '普京将以视频方式参加G20，欧洲面临两难',
      'Putin to join G20 by video link, says Kremlin, as Trump prepares to host Miami summit',
      '金融时报与卫报 12 月 13 日报道，克里姆林宫表示俄罗斯总统普京将以视频方式参加在迈阿密举行的 G20 峰会，特朗普则准备主持这场会议。英国首相候选人伯纳姆表示将在峰会上就乌克兰问题"当面质问"普京，但包括冯德莱恩在内的欧洲领导人不会因此抵制普京的视频参与。普京的虚拟出席使欧洲在"接触还是孤立"俄罗斯的问题上陷入两难。（金融时报）',
      '金融时报', '全球多边',
      'https://www.ft.com/content/8b8464dc-6411-4d90-8bc0-f54f1ef87fb1',
      85, '2026-12-13'),

    A('wf1214_23',
      '研究称美等发达国家欠中国高达25万亿美元"气候债务"',
      'US and developed countries owe China up to US$25 trillion in ‘climate debt’, finds study',
      '南华早报 12 月 14 日报道，中国研究人员建立新的核算模型重新评估历史气候责任，估算发达国家的过度排放（约一半来自美国）已侵占中国碳空间 64 年，造成高达 25.24 万亿美元的经济成本，约相当于美国联邦债务的 62%。这一研究从历史排放责任角度为气候谈判提供中方视角的论据。（南华早报）',
      '南华早报', '全球多边',
      'https://www.scmp.com/news/china/science/article/3377717/us-and-developed-countries-owe-china-us25-trillion-climate-debt-finds-study',
      82, '2026-12-14'),

    A('wf1214_24',
      '纽约时报：中国股市表现全球最差，折射经济深层问题',
      'China keeps disappointing even the pessimists',
      '金融时报 12 月 14 日报道，中国股市成为全球表现最差的主要市场，即便是对其持悲观态度者也屡屡失望。报道指出，股市持续低迷折射出中国经济面临的需求不足、企业信心与结构性挑战等问题。在中央经济工作会议部署 2027 年经济工作之际，市场表现成为观察中国经济动能的重要窗口。（金融时报）',
      '金融时报', '经贸动向',
      'https://www.ft.com/content/aa930e3b-a67f-4e36-8bf4-41514d1b7e58',
      82, '2026-12-14'),

    A('wf1214_25',
      '澳大利亚绿党要求严控AI，阿尔巴尼斯会见OpenAI与Anthropic高管',
      '‘Gambling with our survival’: Greens call for urgent AI controls as Albanese meets OpenAI and Anthropic bosses',
      '《卫报》12 月 14 日报道，澳大利亚绿党领袖大卫·舒布里奇要求政府紧急对先进人工智能技术实施严格管控，警告否则将是"拿我们在地球上的生存赌博"。与此同时，总理阿尔巴尼斯会见了 OpenAI 与 Anthropic 的高管。舒布里奇还拒绝工党拟议的版权改革，可能使政府的 AI 计划受挫，反映 AI 治理在澳大利亚的争议。（卫报）',
      '卫报', 'AI与科技',
      'https://www.theguardian.com/australia-news/2026/dec/14/artificial-intelligence-david-shoebridge-albanese-cyber-attacks-hacks',
      80, '2026-12-14'),

    A('wf1214_26',
      '南京大屠杀89周年，中国警告日本军国主义"遗毒"',
      'China warns of ‘lingering poison’ of Japanese militarism on Nanking massacre anniversary',
      '南华早报 12 月 13 日报道，中国国务院副总理刘国忠在南京大屠杀遇难同胞纪念馆公祭仪式上警告日本军国主义的"遗毒"依然存在。今年是南京大屠杀 89 周年，也是设立国家公祭日以来的第 13 个公祭日。刘国忠表示"80 多年过去了，日本军国主义的遗毒仍未消散"。（南华早报）',
      '南华早报', '地区局势',
      'https://www.scmp.com/news/china/diplomacy/article/3377890/china-warns-lingering-poison-japanese-militarism-nanking-massacre-anniversary',
      80, '2026-12-13'),
]

# 校验
assert len(arts) == 26, len(arts)
assert len({a['url'] for a in arts}) == 26, 'dup url'
for a in arts:
    assert a['date'] in ('2026-12-13', '2026-12-14'), (a['id'], a['date'])
    assert 60 <= len(a['summary']) <= 620, (a['id'], len(a['summary']))

if os.path.exists(POOL):
    shutil.copy(POOL, f'{BASE}/data/news-webfetch.json.bak-20261214-prepool')
json.dump({'articles': arts}, open(POOL, 'w'), ensure_ascii=False, indent=1)
back = json.load(open(POOL))['articles']
print('written:', len(back))
print('date dist:', {d: sum(1 for a in back if a['date'] == d) for d in ('2026-12-13', '2026-12-14')})
print('>=88:', sum(1 for a in back if a['priority_score'] >= 88))
print('summary len min/max:', min(len(a['summary']) for a in back), max(len(a['summary']) for a in back))

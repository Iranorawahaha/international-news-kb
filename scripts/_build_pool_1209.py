#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 期国际池构建（手写中文标题与摘要，事实来自 RSS 原文描述）"""
import json, os, shutil

BASE = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50'
POOL = f'{BASE}/data/news-webfetch.json'
COL = '2026-12-09 09:30:00'

def A(id_, zh, en, summary, src, cat, url, score, date, summit=False):
    return {
        'id': id_, 'title': zh, 'title_zh': zh, 'title_en': en,
        'summary': summary, 'summary_zh': summary,
        'source': src, 'category': cat, 'keywords': [], 'url': url,
        'priority_score': score, 'is_summit_level': summit, 'date': date,
        'collectedAt': COL,
    }

arts = [
    # ============ 中美博弈 ============
    A('wf1209_01',
      '美国起诉麦格士佩相关高管，指其向中国转运 25 亿美元英伟达芯片',
      'US indicts Megaspeed-linked executive in US$2.5 billion Nvidia chip-smuggling case',
      '美国司法部 12 月 8 日解封更新起诉书，指控一名中国科技企业高管与新加坡麦格士佩（Megaspeed）公司合作，串通一名美籍华人和一名台湾商人规避美国出口管制，将搭载英伟达高端芯片的服务器转运至中国，涉案金额约 25 亿美元。起诉书称，被告通过第三地中转、伪造最终用户信息等方式掩盖货物流向。这是英伟达首席执行官黄仁勋公开承认存在芯片走私问题后，美方公布的首批刑事指控。麦格士佩此前因黄仁勋与该公司前高管黄乐的私人关系受到美方审查，黄乐被部分美国官员指称与中国情报机构有联系，中方否认相关说法。（南华早报）',
      '南华早报', '中美博弈',
      'https://www.scmp.com/news/china/diplomacy/article/3377346/chinese-ceo-working-behalf-megaspeed-diverted-nvidia-ai-chips-china-us-indictment-alleges',
      96, '2026-12-08'),

    A('wf1209_02',
      '纽时：麦格士佩多名人员与中国国安部门保持联系',
      'Megaspeed, an Nvidia Customer, Had Multiple Contacts With China’s Spy Agency',
      '《纽约时报》12 月 8 日援引美方情报称，除黄乐之外，麦格士佩公司还有多名人员与中国国家安全部有过接触，显示双方关系比此前公开认知更深。报道指出，这些接触发生在该公司大量采购英伟达高端芯片、并向中国转运服务器期间，美方情报机构据此判断其并非单纯的商业行为。黄乐为麦格士佩前高管，被部分美国官员指称与中国情报机构有联系，中方对此予以否认。该报道与司法部当日解封的起诉书形成呼应，把英伟达芯片流向问题推向国会与司法程序的双重审视。（纽约时报）',
      '纽约时报', '中美博弈',
      'https://www.nytimes.com/2026/12/08/us/politics/nvidia-megaspeed-huang-china-mss.html',
      92, '2026-12-08'),

    A('wf1209_03',
      '英伟达总法律顾问向国会承认：收购以色列企业时与中方有“非公开”约定',
      "Nvidia made 'non-public' agreement with China, top lawyer tells Congress",
      '英国广播公司 12 月 8 日报道，英伟达总法律顾问蒂姆·泰特在向美国国会作证时承认，公司在收购一家以色列企业时曾与中方达成“非公开”约定，相关条款在闭门听证中被议员反复追问。泰特同时就公司对华芯片销售、以及首席执行官黄仁勋与麦格士佩前高管黄乐的私人关系接受质询。国会于 12 月 7 日公开了这份闭门证词记录。报道称，议员关注的核心是：英伟达是否以技术转让或本地化承诺换取中国市场准入，以及这些承诺是否向美国政府完整披露。（BBC）',
      'BBC', '中美博弈',
      'https://www.bbc.co.uk/news/articles/cqpv9xw7dg8zo',
      90, '2026-12-08'),

    A('wf1209_04',
      '英伟达律师国会作证五点：对华芯片销售与黄仁勋私人关系成焦点',
      'Nvidia lawyer grilled by Congress: 5 takeaways on China chip sales, Jensen Huang’s relationship',
      '南华早报 12 月 8 日梳理美国国会公布的英伟达总法律顾问泰特闭门证词，归纳五点：一是英伟达对华销售的产品型号与性能参数逐案申领许可；二是公司承认在收购以色列企业时与中方存在非公开约定；三是议员质疑黄仁勋与麦格士佩前高管黄乐的关系是否影响公司决策；四是泰特称公司内部合规流程存在改进空间；五是国会将把证词移交相关委员会继续审查。报道称，这份记录公开的时点紧接司法部对麦格士佩相关人员的起诉，构成行政与立法两条线并进的态势。（南华早报）',
      '南华早报', '中美博弈',
      'https://www.scmp.com/news/us/economy-trade-business/article/3377206/nvidia-lawyer-grilled-congress-5-takeaways-china-chip-sales-jensen-huangs-relationship',
      89, '2026-12-08'),

    A('wf1209_05',
      '万斯称美方已告知黄仁勋“未被调查”',
      'US told Nvidia’s Jensen Huang he is not under investigation, Vance says',
      '南华早报 12 月 8 日报道，美国副总统万斯在华盛顿对记者表示，美方已明确告知英伟达首席执行官黄仁勋“他不在调查范围内”，“他从来不是调查对象”。万斯同时称，国会就这家全球最大芯片企业举行的公开听证提出了关于先进半导体的“合理关切”，并鼓励国会“认真对待”相关问题。报道指出，这一表态与司法部同一天解封的麦格士佩案起诉书形成微妙对照：行政当局试图把调查边界限定在具体涉案人员，而国会把矛头指向企业对华销售与内部治理。（南华早报）',
      '南华早报', '中美博弈',
      'https://www.scmp.com/news/world/united-states-canada/article/3377195/us-told-nvidias-jensen-huang-he-not-under-investigation-vance-says',
      90, '2026-12-08'),

    A('wf1209_06',
      '英伟达股价续跌，称因黄仁勋私人关系导致财报延期',
      "Nvidia shares fall further as Huang's affair delays financial filing",
      '英国广播公司 12 月 8 日报道，英伟达股价延续跌势，公司表示在财务报告内部控制中发现“重大缺陷”，相关缺陷与首席执行官黄仁勋的私人关系事件有关，并因此无法按期提交季度报告。报道称，这是这家全球市值最高的芯片企业首次公开承认治理层面的实质性问题，投资者担忧其内控与信息披露流程能否支撑当前估值。此前英伟达已因对华芯片销售、以及黄仁勋与麦格士佩前高管黄乐的私人关系受到国会与司法部门双重审查。（BBC）',
      'BBC', '中美博弈',
      'https://www.bbc.co.uk/news/articles/cmvg2ljp9lrdo',
      88, '2026-12-08'),

    A('wf1209_07',
      '习特年内第四次会晤前瞻：迈阿密 G20 场边，双方或只求稳住关系',
      'What to expect when Xi Jinping and Donald Trump meet for a fourth time in 2026',
      '南华早报 12 月 8 日援引多名知情人士报道，中国国家主席习近平与美国总统特朗普下周将在迈阿密二十国集团峰会期间举行年内第四次会晤，但双方在关键议题上宣布突破的可能性不大。报道称，包括釜山贸易安排在内的多项议程谈判已经放缓，两国领导人更可能聚焦维持个人层面的沟通渠道与关系稳定。文章梳理了会晤可能涉及的礼宾安排、经贸议题，以及双方在芯片出口管制与台海问题上的分歧，认为在紧张情绪回升的背景下，此次会晤的定位更接近“管控分歧”而非“达成交易”。（南华早报）',
      '南华早报', '中美博弈',
      'https://www.scmp.com/news/china/diplomacy/article/3377240/what-expect-when-xi-jinping-and-donald-trump-meet-4th-time-2026',
      94, '2026-12-08', True),

    A('wf1209_08',
      '美国 10 月贸易逆差扩大，AI 芯片进口激增抵消关税效果',
      'U.S. Trade Deficit Spikes in October, Defying Trump’s Goals',
      '《纽约时报》12 月 8 日报道，美国 10 月贸易逆差继续攀升，与特朗普政府缩减逆差的目标背道而驰。报道称，主要推动力是人工智能数据中心建设带动的高价 AI 芯片及服务器进口激增，这类进口在统计上计入货物贸易逆差，客观上却支撑了美国 AI 算力扩张。经济学家指出，关税措施压低了部分消费品进口，但难以抵消 AI 相关资本品进口的快速增长，逆差结构由此发生改变。报道认为，这一数据将使白宫在贸易政策上面临更多解释压力。（纽约时报）',
      '纽约时报', '中美博弈',
      'https://www.nytimes.com/2026/12/08/business/economy/us-trade-deficit-ai-chips.html',
      88, '2026-12-08'),

    A('wf1209_09',
      '报告称中国产业补贴规模全球第一，引发各国政策竞赛',
      'China’s subsidies fuel global industrial policy arms race, report finds',
      '南华早报 12 月 8 日报道，战略与国际研究中心当日发布的报告称，中国在补贴和其他产业政策工具上的支出规模居全球首位，美国等国正在缓慢缩小差距。报告作者、该中心高级顾问斯科特·肯尼迪称，“中国引发了一场全球产业政策支出的军备竞赛”。报告统计了各国在直接补贴、税收优惠、政策性信贷与政府采购等渠道的投入，认为这一竞赛正在重塑全球产业分工并推高各国财政负担。报道指出，该报告发布时点正值欧盟准备推出新的经济防御工具之际。（南华早报）',
      '南华早报', '中美博弈',
      'https://www.scmp.com/news/china/article/3377200/chinas-subsidies-fuel-global-industrial-policy-arms-race-report-finds',
      90, '2026-12-08'),

    # ============ AI·科技 ============
    A('wf1209_10',
      'Anthropic 收紧新模型开放范围，网络安全界警告 AI 攻击风险上升',
      'Anthropic restricts new AI models over hacking fears as cyber-security warnings grow',
      '英国广播公司 12 月 9 日报道，Anthropic 以防范黑客滥用为由收紧新一代人工智能模型的开放范围，多家科技巨头同时敦促各类机构加强网络安全防护，理由是担忧 AI 被用于发动网络攻击。报道称，这一轮警告的背景是近期出现的安全研究突破：AI 模型在辅助发现加密协议弱点方面表现出超出预期的能力，引发各国政府对关键通信与金融基础设施安全的关切。业界人士称，攻防双方都在快速引入 AI 工具，防御方的准备时间窗口正在收窄。（BBC）',
      'BBC', 'AI·科技',
      'https://www.bbc.co.uk/news/articles/cmg46px4gee7o',
      91, '2026-12-09'),

    A('wf1209_11',
      'Anthropic 禁止用 Claude 破解加密系统，美国家安全局酝酿限制',
      'Anthropic bans using Claude chatbot to crack encryption systems',
      '英国《卫报》12 月 8 日报道，Anthropic 宣布禁止用户使用其旗舰聊天机器人 Claude 从事破解互联网安全通信与交易加密保护的研究，相关条款已写入使用政策。报道称，这一调整与美国国家安全局正在考虑限制“AI 辅助密码学研究”的消息同步出现。此前有研究显示，AI 模型能够在密码分析环节提供有效辅助，各国政府与科技业界对由此带来的安全风险担忧上升。Anthropic 表示，禁止的是以破解为目的的使用，用于防御性安全研究的情形不受影响。（卫报）',
      '卫报', 'AI·科技',
      'https://www.theguardian.com/technology/2026/dec/08/anthropic-claude-ai-encryption',
      89, '2026-12-08'),

    A('wf1209_12',
      '美国家安全局称外国行为体正“积极瞄准”美国主要 AI 企业',
      'NSA says foreign actors are ‘actively targeting’ leading US AI companies',
      '英国《金融时报》12 月 9 日报道，美国国家安全局表示，外国行为体正在“积极瞄准”美国主要人工智能企业，试图获取模型权重、训练数据与关键算法。报道称，这一判断发布于各界对支撑网络安全的底层技术稳健性担忧加剧之际。美方官员称，攻击手段包括针对研究人员的社会工程、供应链渗透与云环境入侵，部分案件已进入调查程序。该表态与同日 Anthropic 收紧模型使用政策、以及微软关于 AI 安全“时间不多”的警告，共同构成美国政府对 AI 安全风险的集中发声。（金融时报）',
      '金融时报', 'AI·科技',
      'https://www.ft.com/content/fee70276-92d9-4a2d-a028-aa1a07c632df',
      90, '2026-12-09'),

    A('wf1209_13',
      '微软警告：AI 安全问题上世界“时间已经不多”',
      'World on borrowed time with AI safety, Microsoft warns',
      '英国广播公司 12 月 9 日报道，微软总裁布拉德·史密斯表示，世界不应等到“真正灾难性的事件”发生后才采取行动，各国需要在 AI 安全治理上加快进度。报道称，史密斯呼吁建立类似航空业的安全事故报告机制，并要求开发前沿模型的企业承担相应责任。这一表态出现在多国政府收紧 AI 监管、以及多起涉及聊天机器人的安全事件之后。微软方面称，AI 能力的扩散速度快于防护体系的建设速度，产业界与监管者需要形成常态化的风险通报渠道。（BBC）',
      'BBC', 'AI·科技',
      'https://www.bbc.co.uk/news/articles/c5vg2zxnz743o',
      88, '2026-12-09'),

    A('wf1209_14',
      '海光将发布新一代 GPU，性能对标“国际主流”产品',
      'China’s Hygon to unveil new GPU that rivals ‘international mainstream’ products',
      '南华早报 12 月 9 日报道，中国芯片企业海光信息即将发布新一代图形处理器 DCU-4G，据称在计算集群性能上可与“国际主流”产品竞争。报道援引中国财经媒体称，该芯片将于本月晚些时候与基于其构建的新一代超级节点集群一同亮相。文章指出，在美国芯片限制持续收紧的背景下，中国主要 GPU 厂商正加快产品迭代节奏，试图以集群化方案弥补单卡性能差距，海光此举被视为国产算力替代的最新进展。（南华早报）',
      '南华早报', 'AI·科技',
      'https://www.scmp.com/tech/tech-war/article/3377362/chinas-hygon-unveil-new-gpu-rivals-international-mainstream-products',
      89, '2026-12-09'),

    A('wf1209_15',
      '世界级化学工程学家陈景光离开美国实验室回国任教',
      'World-leading chemist Chen Jingguang picks China after decades in top US labs',
      '南华早报 12 月 8 日报道，世界知名化学工程学家陈景光在美工作四十余年后回到中国，将在母校南京大学从零组建工程学院。现年 65 岁的陈景光是清洁能源催化剂领域的先驱，也是全球被引次数最高的科学家之一。报道称，他上周已出现在南京大学一场青年科学家论坛上，并邀请与会者加入其筹建中的学院。文章认为，此次人才流动是中美科技人才格局变化的又一例证，近年来已有若干在美顶尖华人科学家选择全职回国。（南华早报）',
      '南华早报', 'AI·科技',
      'https://www.scmp.com/news/china/science/article/3377225/world-renowned-chemist-chen-jingguang-picks-china-after-decades-top-us-labs',
      86, '2026-12-08'),

    A('wf1209_16',
      '中国占全球无人机专利逾 75%，国防关联高校居前列',
      'Defence-linked universities lead as China secures 75% of global drone patents',
      '南华早报 12 月 8 日报道，英国知识产权律所 Mathys & Squire 当日发布的研究显示，去年全球授予的无人机专利中超过 75% 归属中国实体，中国机构在 7750 件专利中获得 5857 件，美国以 803 件位居第二。报告称，军事与国防关联高校在中国无人机专利活动中处于领先位置。研究发布时点正值珠海航展举行，中国多家国有企业在本届航展集中展示无人机蜂群、模块化无人舰艇等装备，产业与专利布局形成呼应。（南华早报）',
      '南华早报', '中美博弈',
      'https://www.scmp.com/news/china/military/article/3377229/defence-linked-universities-lead-china-secures-75-global-drone-patents',
      88, '2026-12-08'),

    # ============ 中国外交 ============
    A('wf1209_17',
      '习近平会见波兰总理图斯克，呼吁波兰助中欧弥合分歧',
      'China urges Poland to help bridge divide with EU in era of global uncertainty',
      '南华早报 12 月 8 日报道，中国国家主席习近平当日在北京会见波兰总理图斯克时表示，在全球不确定性上升的背景下，加强中欧合作“尤为重要”。习近平称，中欧之间的许多分歧是暂时的，可以在发展过程中解决，并呼吁波兰为弥合中欧分歧发挥桥梁作用。报道援引中国外交部声明称，图斯克此访涉及乌克兰问题与双边经贸议题。同日，国务院总理李强同图斯克举行会谈，全国人大常委会委员长赵乐际也会见了图斯克。（南华早报）',
      '南华早报', '中国外交',
      'https://www.scmp.com/news/china/diplomacy/article/3377321/china-urges-poland-help-bridge-divide-eu-era-global-uncertainty',
      92, '2026-12-08', True),

    A('wf1209_18',
      '纽时：波兰总理在北京称俄罗斯对全欧洲构成威胁',
      'Russia Poses a Threat to All of Europe, Polish Leader Tells Beijing',
      '《纽约时报》12 月 8 日报道，波兰总理图斯克加入近期欧洲领导人接连访华的队列，在北京与中方高层会晤，希望推动北京调整在乌克兰战争与双边贸易上的做法。报道称，图斯克此前公开表示俄罗斯对整个欧洲构成威胁，此访试图说服中方在乌克兰问题上发挥更积极作用，同时为波兰在中欧之间争取沟通渠道。文章分析认为，欧洲领导人的密集访华反映其在安全上依赖美国、经济上难以与中国切割的两难处境，也说明北京正尝试借双边渠道缓和与布鲁塞尔的紧张。（纽约时报）',
      '纽约时报', '中国外交',
      'https://www.nytimes.com/2026/12/08/world/europe/tusk-poland-china-russia-ukraine.html',
      90, '2026-12-08'),

    A('wf1209_19',
      '贝森特称中国是美方孤立伊朗行动的“非常好的伙伴”',
      'China a ‘very good partner’ in US campaign to isolate Iran, Bessent says',
      '南华早报 12 月 9 日报道，美国财政部长贝森特表示，在美方推动把伊朗排除出全球经济的行动中，中国已成为“非常好的伙伴”，并反驳了北京仍是德黑兰石油贸易主要支撑的说法。贝森特称“中国一直是很好的伙伴”，并称“他们已经没有伊朗石油可买”，同时提到与中方进行了“充分讨论”，合作贯穿多个渠道。报道指出，美方当日宣布新一轮制裁，针对伊朗石油运输网络；这一表态与美方此前对中国采购伊朗石油的批评形成语气上的明显转变。（南华早报）',
      '南华早报', '中国外交',
      'https://www.scmp.com/news/us/article/3377345/china-very-good-partner-us-campaign-isolate-iran-bessent-says',
      87, '2026-12-09'),

    # ============ 中欧与盟友 ============
    A('wf1209_20',
      '欧盟拟大修经济防御工具，为对华加征关税与反制开辟快车道',
      'EU reaches for economic heavy artillery as China trade fears mount',
      '南华早报 12 月 9 日报道，欧盟委员会将于 12 月 10 日启动对欧盟经济防御体系的全面改革，提出一套更具进攻性的政策工具，使布鲁塞尔更容易对中国商品加征关税、并回应北京的经济反制。报道称，其看到的 52 页工作文件还提议赋予欧盟限制“潜在危险技术”的权力，可能涉及禁止部分汽车零部件、传感器与软件。文章认为，此举标志着欧盟对华经贸政策从“去风险”向更具主动性的防御工具建设转变，也反映出欧洲产业界对产能与竞争压力的焦虑上升。（南华早报）',
      '南华早报', '中欧与盟友',
      'https://www.scmp.com/news/china/article/3377349/eu-reaches-economic-heavy-artillery-china-trade-fears-mount',
      91, '2026-12-09'),

    A('wf1209_21',
      '从自由贸易旗手到对华鹰派：欧洲立场为何转向',
      'The great reversal: how Europe’s free traders turned into China hawks',
      '南华早报 12 月 8 日发表分析文章，梳理欧洲对华经贸立场的变化轨迹。文章回顾 2024 年德国汽车工业协会竭力阻止欧盟对中国产电动汽车加征反补贴税，最终布鲁塞尔仍决定征收最高 35.3% 的关税；到今年，欧洲主要经济体的产业界与政界普遍转向支持更强硬的贸易防御措施。文章认为，中国制造业产能与出口结构的变化，是推动欧洲从“自由贸易旗手”转向“对华鹰派”的根本原因，这一转向也为欧盟委员会本周推出新的经济防御工具提供了政治基础。（南华早报）',
      '南华早报', '中欧与盟友',
      'https://www.scmp.com/news/china/diplomacy/article/3377231/great-reversal-how-europes-free-traders-turned-china-hawks',
      84, '2026-12-08'),

    # ============ 地区局势 ============
    A('wf1209_22',
      '珠海航展首秀“天山”发动机，配装新一代隐身战机',
      'China debuts next-gen stealth fighter Tianshan engine at Zhuhai air show',
      '南华早报 12 月 8 日报道，中国航空发动机集团在珠海航展首次公开展出为其先进隐身战机配套的“天山”发动机，银灰色外壳的展品位于展台中央。报道称，这是中国目前推力最大的军用航空发动机之一，厂商同时披露了相关改进型号的研制进展。文章指出，珠海航展每两年举办一次，本届为第十六届，发动机与整机同台展示被视为中国航发自主化程度提升的标志，也回应了外界对国产战机动力依赖进口的长期质疑。（南华早报）',
      '南华早报', '地区局势',
      'https://www.scmp.com/news/china/military/article/3377265/china-debuts-next-gen-stealth-fighter-tianshan-engine-zhuhai-air-show',
      89, '2026-12-08'),

    A('wf1209_23',
      '珠海航展歼-10 着陆前一刻复飞，避免可能事故',
      'Chinese J-10 fighter aborts landing moments before touchdown at Zhuhai air show',
      '南华早报 12 月 9 日报道，12 月 8 日上午珠海航展现场，一架歼-10 战斗机在即将接地前执行复飞，避免了可能的事故。该机隶属空军“八一”飞行表演队，当时正与其他战机依次返场着陆，此前刚完成飞行表演。事件发生在第十六届中国国际航空航天博览会第二个上午。报道称，复飞是飞行员应对跑道占用或姿态异常的标准处置动作，现场观众目击战机拉升后重新加入航线，随后安全落地。（南华早报）',
      '南华早报', '地区局势',
      'https://www.scmp.com/news/china/military/article/3377355/chinese-j-10-fighter-aborts-landing-moments-touchdown-zhuhai-air-show',
      86, '2026-12-09'),

    A('wf1209_24',
      '中国展示“云影”系列自杀式无人机，15 分钟下线一架',
      'China reveals Cloud Shadow strike drones that can be built like cars in 15 minutes or less',
      '南华早报 12 月 9 日报道，中国在珠海航展展出“云影-200”（CS-200）与“云影-500”（CS-500）两型单程攻击无人机，制造商中国航空工业集团称其按汽车化流水线方式生产，单架下线时间可短至 15 分钟。报道称，这两型无人机设计强调“极致性价比、批量生产、可消耗性与智能蜂群协同”，定位是以低成本实现饱和式打击。文章认为，此类装备的公开亮相反映出中国无人机产业正把民用制造能力转化为军事量产优势。（南华早报）',
      '南华早报', '地区局势',
      'https://www.scmp.com/news/china/military/article/3377361/china-reveals-cloud-shadow-strike-drones-can-be-built-cars-15-minutes-or-less',
      87, '2026-12-09'),

    A('wf1209_25',
      '珠海航展展出长征九号 B 一级发动机段，30 机并联布局',
      'Zhuhai air show visitors get a first look at engine for Starship rival Long March-9B',
      '南华早报 12 月 8 日报道，中国在珠海航展首次公开新一代重型运载火箭长征九号 B 的一级发动机段全尺寸白色模型，采用 30 台发动机并联布局，跨度约 10 米，旁边同时展出 1∶10 比例的火箭整体模型。报道称，该火箭定位于支撑中国火星及更远深空探测任务，与可重复使用重型火箭形成运力梯次。文章指出，本届航展同时展出了商业航天与国家队多型运载器，反映中国正加快重型运力与深空探测能力建设。（南华早报）',
      '南华早报', '地区局势',
      'https://www.scmp.com/news/china/military/article/3377207/zhuhai-air-show-visitors-get-first-look-huge-engine-model-long-march-9b',
      86, '2026-12-08'),

    A('wf1209_26',
      '珠海航展“飞刃”亮相，凸显中国模块化无人舰艇路线',
      'Zhuhai air show: Flying Blade highlights China’s push for modular naval drones',
      '南华早报 12 月 8 日报道，中国在珠海航展集中展示多型无人水面舰艇，从中小型武装艇到 500 吨级平台，突出可按任务重构的模块化设计，其中“飞刃”型号被视为中国模块化海上无人装备发展方向的代表。报道称，这是珠海航展 30 年历史上首次设立无人船艇专题展区，参展单位涵盖国有船厂与民营科技企业，反映中国海上无人装备产业正从单一平台向体系化、多样化发展。（南华早报）',
      '南华早报', '地区局势',
      'https://www.scmp.com/news/china/military/article/3377263/zhuhai-air-show-flying-blade-highlights-chinas-push-modular-naval-drones',
      85, '2026-12-08'),

    A('wf1209_27',
      '中国在珠海航展展出“阿特拉斯”AI 蜂群无人机出口型',
      'China showcases export version of Atlas AI drone swarm at Zhuhai air show',
      '南华早报 12 月 8 日报道，中国电子科技集团在珠海航展展出车载发射的“阿特拉斯”（ATLUSS-A180）人工智能蜂群无人机系统的出口型号。该系统今年 3 月才首次展示完整能力，此次即推出可供外销的版本。报道称，系统以车载多管发射装置投放多架无人机，依靠机间协同算法执行侦察与打击任务，被视为中国把蜂群技术推向国际市场的最新动作，也意味着该类装备已进入批量化与外贸阶段。（南华早报）',
      '南华早报', '地区局势',
      'https://www.scmp.com/news/china/diplomacy/article/3377308/china-showcases-export-version-atlas-ai-drone-swarm-zhuhai-air-show',
      86, '2026-12-08'),

    A('wf1209_28',
      '台湾东部实弹演习首度纳入无人机打击科目',
      'Drones debut in Taiwan live-fire drill as PLA piles pressure on its eastern side',
      '南华早报 12 月 8 日报道，台湾方面在年度东部防卫演习中首次把无人机打击纳入实弹科目，演习当日在台东县举行。报道称，此举意在应对解放军可能的两栖攻击，随着解放军在西太平洋活动频率上升，台湾东部从过去相对安全的后方变为潜在前线。文章指出，台湾方面正加快无人系统部署与反登陆战力建设，但相关产业能力与兵力规模仍受限，短期内难以形成完整的不对称作战体系。（南华早报）',
      '南华早报', '地区局势',
      'https://www.scmp.com/news/china/military/article/3377266/drones-debut-taiwan-live-fire-drill-pla-piles-pressure-its-eastern-side',
      88, '2026-12-08'),

    A('wf1209_29',
      '中国建成全球最精细地球重力场模型，可在 GPS 受扰时辅助导航',
      'China’s precise gravity field map could guide long-range weapons when GPS goes down',
      '南华早报 12 月 9 日援引新华社报道，中国测绘科学研究院与武汉大学团队建成迄今全球最精细的地球重力场模型，空间分辨率约 1.85 公里。研究人员称，这一数学化重力场图可在卫星信号受干扰时，为远程飞行器提供自主定位辅助。报道指出，重力场匹配导航是惯性导航的重要补充手段，对远程精确投送与水下长航时航行具有潜在价值，相关成果已在测绘与航天领域进入应用验证阶段。（南华早报）',
      '南华早报', '地区局势',
      'https://www.scmp.com/news/china/science/article/3377236/chinas-precise-gravity-field-map-could-guide-long-range-weapons-when-gps-goes-down',
      87, '2026-12-09'),

    # ============ 美国内政 ============
    A('wf1209_30',
      '白宫公关主任史蒂文·张将离任，中期选举后核心圈再失一员',
      'Trump’s sharp-tongued Chinese-American spokesman Steven Cheung to exit White House',
      '南华早报 12 月 9 日报道，白宫公关主任史蒂文·张将于 2027 年初离开白宫转往私营部门，结束与特朗普长达十年的合作。报道称，他是特朗普最亲近、最忠诚的盟友之一，曾参与三次总统竞选并在两届政府任职。此次离任被视为共和党中期选举受挫后，总统核心圈子又一次重要人事变动。《纽约时报》与《卫报》同日报道同一消息，均提到白宫新闻团队中长期任职者进一步减少，沟通团队稳定性受到影响。（南华早报）',
      '南华早报', '美国内政',
      'https://www.scmp.com/news/us/politics/article/3377353/trumps-sharp-tongued-chinese-american-spokesman-steven-cheung-exit-white-house',
      88, '2026-12-09'),
]

# 校验
assert len(arts) == 30, len(arts)
assert len({a['url'] for a in arts}) == 30, 'dup url'
for a in arts:
    assert a['date'] in ('2026-12-08', '2026-12-09'), a['date']
    assert 60 <= len(a['summary']) <= 620, (a['id'], len(a['summary']))

if os.path.exists(POOL):
    shutil.copy(POOL, f'{BASE}/data/news-webfetch.json.bak-20261209-pre')
json.dump({'articles': arts}, open(POOL, 'w'), ensure_ascii=False, indent=1)
# 回读校验
back = json.load(open(POOL))['articles']
print('written:', len(back))
print('date dist:', {d: sum(1 for a in back if a['date'] == d) for d in ('2026-12-08', '2026-12-09')})
print('>=88:', sum(1 for a in back if a['priority_score'] >= 88))
print('summary len min/max:', min(len(a['summary']) for a in back), max(len(a['summary']) for a in back))

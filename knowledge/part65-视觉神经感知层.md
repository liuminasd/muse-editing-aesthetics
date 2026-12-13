# part65 视觉神经科学与感知层

> 任务59。仰止审美深挖：从「好不好看」下钻到「眼睛和大脑先怎样处理画面」。结论先行：**感知层不是照相机，是一台差异检测器**——先报边缘、对比、运动、面孔，再谈意义。设计与剪辑的第一关不是表达，是别跟这台机器的出厂设置打架。
>
> 检索说明：browser.search 多路核实（神经科学期刊/PMC/PubMed/大学讲义优先）；social.search 本轮无可用中文结果，如实标注，不引用。标注：=期刊/原典/多源一致；=由机制推导的设计纪律；=单源或营销口径，不采。

---

## 1. 视觉系统如何处理画面：边缘、对比、运动、中央凹与周边

### 1.1 视网膜先算差异，不传照片
- 视网膜神经节细胞是**中央-周边拮抗感受野**（center-surround）：对均匀光照反应弱，对局部对比（边缘处明暗突变）反应强。水平细胞与无长突细胞的侧抑制（lateral inhibition）进一步锐化边缘。ON 中心与 OFF 中心两条通路并行，分别报「变亮」和「变暗」。
- 编码对比而非绝对亮度，是因为环境光强变化跨多个数量级，神经元响应范围有限——差异编码才能在任何光照下工作。这解释了为什么画面「整体提亮」不如「主体与背景拉开明度差」有效：机器根本不读绝对值，只读差。
- 来源：Wandell《Foundations of Vision》体系综述 https://computervisiononline.com/explains/human-visual-system/ ；视网膜感受野综述 https://fabric.so/p/receptive-fields-and-visual-processing-in-the-retina-study-notes-5DT6sQyrWzlhwYtjZ1wnXs （后者为学习笔记级，机制与教科书一致才采）。

### 1.2 V1 把亮度图翻译成朝向边缘图
- Hubel & Wiesel（1959/1962，1981 诺贝尔奖）：V1 多数神经元对弥散光和光点反应差，对特定**朝向**的线条/边缘反应强，偏离优选朝向反应衰减、正交时近乎沉默。简单细胞有分离的 ON/OFF 子区，复杂细胞朝向选择但位置容忍、许多还选运动方向。
- 设计含义：画面里最先被登记的是轮廓的方向结构。水平线=稳定、垂直线=挺拔、斜线=动势，不是玄学，是朝向柱的出厂偏好被文化放大。构图先查轮廓方向账，再查内容。
- 来源：NYU 感知课程讲义 https://www.cns.nyu.edu/~david/courses/perception/lecturenotes/V1/lgn-V1.html ；Scientific American 综述 https://www.scientificamerican.com/article/how-1-scientist-cracked-the-brains-visual-code/

### 1.3 中央凹与周边：两种机器拼一台
- 中央凹（fovea）：视锥密集、汇聚低（近乎一锥一双极一神经节），分辨率最高、管颜色与细节，但视野极小且需要眼动逐点采样。
- 周边：大量感光细胞汇聚到一个神经节，感受野大、分辨率低，但对弱光和**突然运动**极敏感——周边是警报器，不是阅读器。
- 设计含义：
- 细节、文字、小字号只许放在注视点预期位置；周边放细节等于没放。
- 周边任何闪烁/位移都会触发警报抢注视——贴纸动效、角落水印动画、弹幕式元素都在跟主体抢中央凹。克制不是品味，是别触发警报。
- 竖屏手机观看时屏幕几乎全在中央+近周边，警报阈值更低，边缘动效更贵。

### 1.4 通路分工：大细胞与小细胞
- LGN 大细胞层（magnocellular）传运动与粗空间信息，快；小细胞层（parvocellular）传颜色与精细细节，慢。先到的是「哪有东西在动」，后到的是「它是什么颜色什么质地」。
- 设计含义：钩子帧先给运动/轮廓/明暗结构，质感与色彩是第二拍的事。首帧塞满精细质感但无结构差异，等于把慢通路的货发给快通路的窗口。

---

## 2. 格式塔原理实证：接近、相似、闭合、连续

### 2.1 原理成立，但身份是「强倾向」不是「定律」
- Wertheimer 1923 系统化接近（proximity）、相似（similarity）、好连续（good continuation）、闭合（closure）、共同命运（common fate）。百年研究综述结论：规律成立，但作为**互相竞争组合的强倾向**，不是固定规则。
- 量化证据：Kubovy、Holcombe & Wagemans（1998）点阵实验测得，分组概率随间距增大陡降，且只依赖间距比；Han 等（2001）间距分组判断比形状分组更快更准，脑电信号更早——**间距是分组的第一语言**，形状是第二语言。
- Palmer（1992）补共同区域（common region）：同一轮廓/底色内的元素分组，能压过更近的间距；Palmer & Rock 的连接性（connectedness）被指为最强线索之一，连上线即成一个物体，可压过接近与相似。
- 神经基底：V1/V2 侧向连接与群体编码、边缘归属（border ownership）细胞——早期视觉区已有「这条边属于哪个物体」的登记，不等高级认知。
- 来源：https://designreps-g6kq7c5c4-sandeeps66400-5930s-projects.vercel.app/principles/gestalt-principles （二手整理，引用 Kubovy/Han 原研究才采）；https://mainstreetindependent.com/papers/gestalt-grouping-principles ；AI 模型对照综述 https://gestaltreview.com/gestalt-psychology-and-artificial-intelligence/

### 2.2 四原理的设计翻译
| 原理 | 机制 | 纪律 |
|---|---|---|
| 接近 | 间距先于形状被读 | 分组先用间距，边框是最贵的分组手段（与 part64 一致）；间距差要拉开档位，差一点的间距读作事故 |
| 相似 | 同色/同形/同朝向自动成组 | 相似即承诺：长得像的必须同功能；装饰性相似会骗分组 |
| 闭合 | 缺口被自动补全 | 留白与省略成立的前提是轮廓可补；补不出的省略是残缺。东方留白的感知地基在此 |
| 好连续 | 偏好平滑路径、最小方向突变 | 视线引导线、运镜方向、转场方向咬合的神经根据；方向突变必须有叙事理由 |
| 共同命运 | 同动即同组 | 同步运动的元素被读作一个物体；字幕逐词高亮、贴纸齐动都在用这条，滥用即全屏成一坨 |
| 共同区域/连接 | 同框/连线压过间距 | 卡片底色、描边、连线是强分组，用了就必须真是一组 |

### 2.3 对 AI 生成的警示
- 生成模型对格式塔的复现不完整（综述：接近效应在部分网络出现、相似容量不复制人类上限、闭合错误模式与人分歧）。AI 画面常见的「元素都在、分组全乱」正是格式塔层翻车：手与道具的连接性、人物与背景的图底分离、重复纹理的相似分组失控。质检加一项：眯眼看分组，分组读不出主体即重生。

---

## 3. 注意力捕获：显著性图与面孔优先

### 3.1 显著性图：自下而上的第一票
- 低层特征（朝向、对比、亮度、颜色）在特征图上竞争，胜者全取（winner-take-all）引导注视——Itti 等显著性模型、GBVS 图显著性均以此预测眼动，在无社会刺激时有效。
- 但显著性不是全部：注意力优先级图（priority map）= 物理显著性 + 任务相关性 + **刺激构型**。Mo、He & Fang（J Neurosci 2018）用 fMRI 重建 V1–V3 的面孔优先级图，正立面孔的表征能预测第一眼跳落点，倒置面孔在 V2/V3 耦合消失——构型在早期视觉区就已改写优先级。
- 来源：https://www.jneurosci.org/content/38/1/149.full.txt

### 3.2 面孔优先：社会刺激有专属通道
- Vuilleumier（2000）视觉消退患者实验：左侧面孔被消退的概率显著低于名字或无意义形状；右侧面孔还能让左侧形状更容易被漏掉。面孔在注意力竞争中有特权，与生物/社会价值或纹外区面孔构型的自动提取有关。https://pubmed.ncbi.nlm.nih.gov/10689045/
- Flechsenhar & Gamer（PLoS ONE 2017）：自然场景中头/面孔优先于高显著性区域被注视，**与任务无关也照看**，初始眼动主要指向头部；任务做完注视立刻回到社会特征。作者结论：社会刺激可能有进入优先级图的专属通道。https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0183799
- Downing 等（Cognition 2004）：人体（剪影/火柴人/手）同样优先捕获觉知，优先权给的是「在皮层有强选择性表征的刺激类别」。https://pubmed.ncbi.nlm.nih.gov/15110728/
- 眼动建模研究（Cerf 等，显著性+面孔检测）：自由观看时前两次注视内看向面孔的概率约 88.9%，被要求找非面孔物体时仍有 52% 先看脸；加入面孔通道后注视预测 AUC 大幅提升（0.53→0.71）。https://lacuna.tiptreesystems.com/work/predicting-human-gaze-using-low-level-saliency-combined

### 3.3 设计纪律
- **有脸必先看脸**：画面里只要有脸，文字、产品、字幕的第一注视都输给它。封面脸≥50%（part27）与字幕避脸是同一条神经事实的两面。
- 想让人先看别的东西，要么拿掉脸，要么让脸的视线指向目标（视线是第二优先级通道），要么接受脸先、信息后排节奏。
- 背景里的复制人影、路人脸、海报脸都在偷优先级——part 既有「背景深处无复制人影」负面句，神经根据在此。
- 无脸画面靠显著性竞争：一个最强对比点胜过五个次强点；全屏高饱和=显著性通货膨胀，等于没有重点（与饱和预算同源）。

---

## 4. 运动感知与剪辑连续性的神经基础

### 4.1 MT/V5：方向与速度的专职区
- MT（V5）多数神经元强方向选择，活动与运动知觉决策相关；损伤/经颅刺激失活损害方向辨别。MT 感受野大，由小感受野的局部运动输入汇聚，模式细胞对整体图案运动方向敏感、对局部边缘朝向不变。
- Moutoussis（PNAS 2008）纠偏：V5 活动更受物理刺激支配而非主观知觉本身——「MT 亮=看见动」是过度简化，知觉是多系统交互。https://pmc.ncbi.nlm.nih.gov/articles/PMC2571003/
- 来源：https://pmc.ncbi.nlm.nih.gov/articles/PMC3274219/ ；https://www.eneuro.org/content/6/6/ENEURO.0258-19.2019.full.txt

### 4.2 连续性剪辑：动作连续压倒时空连续
- Magliano 等（Cogn Sci 2011）fMRI+事件分割：剪辑点分三级——时空动作全连续、时空断而动作连、动作也断。**动作不连续对事件分割影响最大，时空不连续影响小**；高阶知觉区有专门机制在时空跳跃中维持动作连续。商业剪辑正是被塑造成支撑事件理解、跨越低层视觉断裂。https://pmc.ncbi.nlm.nih.gov:443/articles/PMC3208769/
- 翻译：观众容忍换机位、跳时间，不容忍动作逻辑断。180 度、视线匹配、屏幕方向（part17）保的是动作地图，不是礼仪。

### 4.3 动作中切的帧级实证
- Shimamura 等（2014）：动作中切时，观众选「最顺」的版本是带约 **125ms 动作重叠**的版本，而非实时直切或跳切；插入图案掩模、甚至同机位时重叠偏好仍在——剪辑点造成瞬间「盲」，需要重复一小段动作来感知平滑。https://psycnet.apa.org/record/2013-39641-001
- Hecht & Kalkofen（2009）动画实验结论方向不同：观察者一致偏好**间隙（省略）**而非重叠。两研究刺激与任务不同（真人动作 vs 动画调整任务），并列标注不合并：重叠还是省略最顺取决于素材类型，真人动作偏重叠约 3 帧（125ms@24fps），图形动画偏省略。https://www.psych.uni-goettingen.de/de/team/kalkofen/kalkofen_files/hecht_kalkofen_2009
- 与 part31「动作 1/3 处切、B 镜早晚 1 帧即重复/跳过」互补：1 帧级误差在感知阈附近，125ms 重叠是「盲区补偿」量级，两者不矛盾——切点位置精度与重叠补偿是两件事。

### 4.4 越轴的神经代价
- Heimann 等（Cogn Sci 2017）高密度 EEG：剪辑普遍触发类似语言/音乐/动作句法违例的早期 ERP；连续剪辑与越轴切在后期成分上分开，差异在空间重映射与意识觉察程度；中央 mu 节律调制提示感觉运动网络参与——越轴不只是「看着别扭」，是大脑要重画空间地图并动用身体模拟。https://onlinelibrary.wiley.com/doi/10.1111/cogs.12439
- 纪律：越轴一次 = 一次重映射税。叙事需要可以付（part17），无意识越轴是白付。AI 分镜对话视线翻车同理。

---

## 5. 色彩感知生理：视锥与对立过程

### 5.1 两阶段模型
- 第一阶段三色：L/M/S 三种视锥（峰值约 560/530/420nm，教材口径）按比例兴奋定义 LMS 空间；单个视锥混淆波长与强度（单变量原理），颜色必须靠比较得出——**颜色是计算结果，不是世界属性**。
- 第二阶段对立编码：视网膜/LGN 把锥信号重编码为对立通道——亮度通道（加权和）、红-绿通道（L−M）、蓝-黄通道（S−(L+M)）。解释了不存在「红绿色」「蓝黄色」、以及后像（适应后看向中性面浮现对立色）。
- 纠偏：生理锥对立机制的极点**不等于** Hering 心理唯一色相（unique hues），把「红绿通道」直接等同心理红绿是过度简化，文献明确区分。
- 皮层 V1→V4 做颜色恒常性：光源变了表面色仍稳定——观众读的是表面色不是像素色，调色跨镜统一的是「表面感」不是数值相等。
- 来源：https://en.wikipedia.org/wiki/Opponent_process （综述级，机制与教科书一致）；https://cognitivepsychology.com/Color_Perception

### 5.2 设计纪律
- **明度通道独立且最快**：先用明度差建层级，色相只做第二层区分（与 part43/47「先饱和明度后色相」同源，此处补生理根据）。灰度图读不出层级，彩色也救不回。
- 对立色并置（红绿、蓝黄高饱和相邻）是通道级最大刺激，短时抓眼、长时疲劳且边缘颤动；克制路线里对立色只许小面积点睛（印章原则 part63 的生理版）。
- 后像效应：高饱和色块停留后切到浅底，残影污染下一镜——闪白/高饱和转场后接奶油白画面要留缓冲帧。
- 红绿色盲是最常见色觉缺陷类型（L/M 通道），红绿区分不许单独承载信息（状态色须加形状/文字冗余）。

---

## 6. 感知流畅度与审美愉悦的神经证据

### 6.1 流畅度理论本体
- Reber、Schwarz & Winkielman（2004）综述：审美愉悦是加工动态的函数，加工越流畅反应越正；图式良好性、图底对比、重复、对称、原型性等变量的效应都可追溯到流畅度变化；启动（priming）同样提升审美判断。美扎根于感知者的加工经验，而非刺激的客观特征本身。
- 调节条件：流畅来源不明/出乎意料时效应最强；一旦归因于无关来源（如知道是滤镜/模板在讨好），愉悦被打折——「模板腔被识破即贬值」的心理机制。
- 来源：https://dornsife.usc.edu/norbert-schwarz/wp-content/uploads/sites/231/2023/11/04_pspr_reber_et_al_beauty.pdf

### 6.2 主观流畅感是中介，不只是速度
- Forster、Fabi & Leder（Front Hum Neurosci 2015）：用假生理反馈操纵「流畅感」本身即可改变喜欢程度，呈现时长（100–400ms）亦影响；耦合越不明显效应越弱。证明起作用的是**主观流畅感受**，不只是客观加工速度。https://public-pages-files-2025.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2015.00373/pdf

### 6.3 美的神经相关物：mOFC
- Ishizu & Zeki（PLoS ONE 2011，21 人 fMRI）：视觉美与音乐美共同激活的只有内侧眶额皮层（mOFC）一处，激活强度与自报美感强度成比例。作者自称理论是试探性的；相关不证明该区「产生」美感。
- Ishizu & Zeki（2013）：审美判断与知觉判断（亮度） engage 不同系统，审美侧含 OFC 内外侧及情感运动规划相关皮下结构——**判美和判亮度是两套系统**，与 part56 四账分开记互证。
- 来源：https://discovery.ucl.ac.uk/id/eprint/1317077/1/1317077.pdf ；http://pmc.ncbi.nlm.nih.gov/articles/PMC3792471/

### 6.4 预测编码修正：流畅不是全部
- Van de Cruys & Wagemans（2011）：伟大作品常公然违反和谐/流畅/好格式塔；艺术家先建预测再摧毁，观众在另一层恢复可预测性，奖励来自**从不确定到可预测的转变**。最优不可预测量存在：太少无聊、太多扰人。
- 2024 整合框架：流畅取决于感知者预期；人也会期待流畅本身（惊喜的流畅）；且人能**价值化不流畅**（认识论目标）——流畅愉悦是默认档，不是天花板。
- 来源：http://pmc.ncbi.nlm.nih.gov/articles/PMC3485793/ ；https://pmc.ncbi.nlm.nih.gov:443/articles/PMC10725759/
- 与既有结论咬合：part43「高级感=高流畅+一点可控新奇」正是预测编码的最优误差点；part30 蔡格尼克打假后「动作已启动结果未落」的钩子，是可回收的预测误差。

---

## 7. 感知层设计纪律（汇总）

1. **差异优先**：主体与背景先拉明度差，整体提亮/加饱和是给不存在的读数加码。
2. **轮廓账先于内容账**：朝向结构（横稳/竖挺/斜动）第一拍被登记，构图先查方向。
3. **周边是警报器**：边缘闪烁位移一律按抢注视计价；装饰动效默认禁止（part64 动效三类）。
4. **快慢通路分工**：首帧给结构与运动，质感色彩第二拍；钩子帧不塞精细纹理。
5. **间距是第一分组语言**：先间距后边框；相似即承诺；同框连线用了必须真同组。
6. **闭合决定省略合法性**：轮廓可补才许留白省略，补不出是残缺。
7. **有脸必先看脸**：信息排节奏让路或借视线引导；背景人脸清零。
8. **显著性预算**：一个最强点 > 五个次强点；全屏高对比=没有重点。
9. **动作连续压倒时空连续**：换机位跳时间可容忍，动作逻辑断不可；越轴付重映射税要有理由。
10. **动作中切真人素材可试约 125ms 重叠**。
11. **明度建层级、色相做区分**；对立色小面积点睛；红绿不单独承载信息。
12. **流畅是地基不是天花板**：先让加工流畅（分组清、层级明、图底分），再放一处可回收的预测误差（新奇/反转/破格）；误差不可回收即事故，可回收即审美奖励。
13. **模板流畅会被归因打折**：流畅感一旦被识破来源（同款滤镜/套路钩子），愉悦贬值——签名细节是对抗归因打折的保险。

## 来源清单
- Wandell 视觉基础综述 https://computervisiononline.com/explains/human-visual-system/
- NYU V1 讲义 https://www.cns.nyu.edu/~david/courses/perception/lecturenotes/V1/lgn-V1.html
- Mo et al. J Neurosci 2018 https://www.jneurosci.org/content/38/1/149.full.txt
- Vuilleumier 2000 https://pubmed.ncbi.nlm.nih.gov/10689045/
- Flechsenhar & Gamer 2017 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0183799
- Downing et al. 2004 https://pubmed.ncbi.nlm.nih.gov/15110728/
- Magliano et al. 2011 https://pmc.ncbi.nlm.nih.gov:443/articles/PMC3208769/
- Heimann et al. 2017 https://onlinelibrary.wiley.com/doi/10.1111/cogs.12439
- Shimamura et al. 2014 https://psycnet.apa.org/record/2013-39641-001
- Hecht & Kalkofen 2009 https://www.psych.uni-goettingen.de/de/team/kalkofen/kalkofen_files/hecht_kalkofen_2009
- Moutoussis PNAS 2008 https://pmc.ncbi.nlm.nih.gov/articles/PMC2571003/
- 对立过程综述 https://en.wikipedia.org/wiki/Opponent_process
- Reber et al. 2004 https://dornsife.usc.edu/norbert-schwarz/wp-content/uploads/sites/231/2023/11/04_pspr_reber_et_al_beauty.pdf
- Forster et al. 2015 https://public-pages-files-2025.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2015.00373/pdf
- Ishizu & Zeki 2011 https://discovery.ucl.ac.uk/id/eprint/1317077/1/1317077.pdf
- Van de Cruys & Wagemans 2011 http://pmc.ncbi.nlm.nih.gov/articles/PMC3485793/
- 流畅/预测/动机整合 2024 https://pmc.ncbi.nlm.nih.gov:443/articles/PMC10725759/
- social.search 本轮无可用中文结果，未引用。

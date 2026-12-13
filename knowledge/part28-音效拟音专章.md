# Part 28 音效与拟音专章

> 定位：补 part5（混音电平/闪避/-14 LUFS）、part11（四层混音、转场三段式、五家族）、part22/24（whoosh 对齐与决策矩阵）之外的细节层——分类库怎么建、拟音怎么补、音效怎么变形、BGM 怎么剪歌、人声怎么修、声音情绪怎么设计。
> 标注：多源一致/官方或本地实查；经验整合；单源或 SEO 口径，只借结构不借数字。

## 0. 总原则

- 音效是标点不是墙纸：宁少勿多，时机必须对齐画面变化，早晚 0.2s 观众都能感到不对。三分钟视频 3–5 个强调音效足够是教程经验值，混剪/卡通类可密得多，按题材走。
- 先静音剪画面，静音不成立的切点音效救不了（part11 已有，此处不展开）。
- 每条音效入库登记：分类、时长、峰值位置（ms）、授权来源、适用情绪。没有峰值位置登记的音效无法自动对齐切点，这是画布音效包的地基。

## 1. 音效分类库

### 1.1 用 UCS 做骨架，不要自创分类

Universal Category System（UCS）是商业音效库通用的免费公开命名/分类体系，文件名以短分类 ID 开头，Pro Sound Effects、Krotos 等库均宣称 UCS 兼容；UCS Finder 收录 753 个 CatID。仰止自建库直接套 UCS 大类命名，后续买库/下免费包都能无痛合并。

### 1.2 六大高频类与代表款

| 类 | 高频款 | 用途 | 备注 |
|---|---|---|---|
| UI/界面 | click 咔哒、pop 气泡、beep 提示音、notification 通知、typing 打字、swoosh 轻扫、success chime 成功音、error buzz 错误音 | 字幕/贴纸出现、按钮动画、清单打勾、数字跳动 | UCS 大类 USER INTERFACE；字幕批量出现时只用一次，不要逐字配 |
| 转场 | whoosh/swish 呼啸、riser 上升、downlifter 下坠、reverse cymbal 反镲、tape stop 磁带停转、glitch stutter 故障卡顿 | 换景、推镜、段落切换、反转前蓄力 | 对齐规则见 part22/24，本篇只补选型：轻 whoosh 400–800ms、sub whoosh 1–2s（part22 已收） |
| 冲击 | impact/hit 重击、boom 低轰、braam 铜管式低鸣、punch 拳击、slam 砸门、thud 闷响、crack 脆裂、stinger 惊吓刺音 | 标题落版、定格、反转、产品登场 | 必须带中频咔哒层，纯低频手机听不见（part11/24 铁律） |
| 环境 | room tone 房间音、city hum 城市嗡鸣、rain 雨、wind 风、birds 鸟、crowd 人群、office 办公室、night insects 夜虫、空调/冰箱嗡鸣、钟表滴答 | 给 AI 画面补空间、治真空感 | 铺底 -45～-25dBFS 分层见 part11；循环首尾交叉淡化防咯噔（part5） |
| 拟音 Foley | 脚步（按地面分）、衣物摩擦、开门/关门、钥匙、杯子落桌、翻纸、拉链、开关、倒水、咀嚼 | 让人物有身体、道具可信 | 见 §2 专章 |
| 卡通 | boing 弹簧、slide whistle 滑哨（上行跳/下行落）、bonk 敲头、splat 拍扁、zip 溜走、pop 弹出、squeak 吱吱、poof 消失烟、dizzy stars 眩晕星、clown horn 小丑喇叭 | 搞笑、萌宠、儿童、表情包式剪辑 | 经典套件多源一致；声音本身讲物理：弹簧=音高抖动衰减的正弦，滑哨=两音间滑音，bonk=金属敲击泛音 |

补充类（按需建）：情绪反应 Reaction（哇、笑声、掌声、倒吸气）、故障 Glitch、胶片 Film（放映机、刮擦）、魔法 Magic（sparkle 闪烁、shimmer）、游戏奖励（coin 金币、level up 升级琶音）。某国产剪辑工具 2026 年音效库即按 Whoosh/Impact/Riser/UI/Glitch/Film/Ambience/Foley/Reaction 九类组织，可作中文界面分类参考。

### 1.3 建库纪律

- 每类先收 5–10 款精品，不要一上来囤几千条没听过的；同款音效全片不连用两次（part24）。
- 文件名：`分类_描述_时长_峰值ms_授权`，如 `WHSH_轻扫左到右_600ms_peak420_CC0.wav`。
- 统一采样率 48kHz、峰值归一到约 -6dBFS 再入库，混音时只调相对电平，不逐条救火。
- 授权台账随库走（part18 纪律）：下载时截授权页，CC0/CC BY/付费分开文件夹。

## 2. 拟音 Foley

### 2.1 三大件：脚步、衣物、道具

全球拟音棚都按三遍组织：Feet（脚步）、Cloth（衣物/移动）、Specifics/Props（道具）。这不是音效堆砌，是表演——同一步伐，重靴踩碎石=威胁，运动鞋踩地毯=小心。

- **脚步**：鞋型、体重、地面、情绪四要素。地面托盘法：浅木框装碎石/沙/土/米，或铺瓷砖/木板/地毯，家里就能做可复现的地面。录主落脚一遍，再补拖步、转身、脚跟蹭地等细节遍。
- **衣物**：皮革短促吱呀、牛仔棉布干而软、冬大衣厚而慢、缎面与尼龙风衣不可互换。按角色同款动作表演（起身、交叉腿、整衣领）；呼吸带动的衬衫微动用安静布料慢速摩擦。衣物是让特写从「照片」变「身体」的关键，最常被漏。
- **道具**：角色碰到的一切——钥匙、杯子、门、纸、武器、刀放台面。能用真物用真物；多录几种速度角度给剪辑留选项。手掌压桌面这类皮肤声用自己的手变压力变位置录。

### 2.2 替代戏法（原理是听感像，不是物像）

椰子壳对敲=马蹄、芹菜折断=骨裂（头骨用核桃）、米/豆倒硬纸或铁皮=雨、玉米粉布袋=雪地咯吱、皮手套+手提包=装备吱呀、玻璃罐盖慢拧/藤篮弯折=吱呀门、金属勺绕钢盆=科幻武器。卡通化慎用芹菜骨裂，容易过火。

### 2.3 录制参数

- 话筒：心形/超心形电容，离轴略偏防快速动作喷风。距离：脚步 30–80cm 略俯、衣物 10–30cm 低增益、道具近录细节再退远补体量；另一源给拟音棚 2–4 英尺（约 60–120cm），差异来自棚 vs 家录，家录取近端。
- 手机录 AI 片拟音：距嘴/物约 20cm、同房间录房间音、每声录 3 条不同重量速度、条间隔 2 秒静音方便切分。
- 衣柜挂满衣服是现成简易录音间。
- 分轨：脚步/衣物/道具/手各一条轨，混音师（或画布）可独立调电平；拟音 EQ 切 80–200Hz 低频防与配乐糊。

### 2.4 AI 视频补拟音清单（核心落地）

AI 生成片最大听感破绽是「人飘在地上、杯子落桌无声、袖子擦镜头无声」。流程：

1. **定格清单 Spotting**：静音看一遍锁定画面，列出每个「碰到东西」的时刻：镜号 | 时间/帧 | 接触 | 需要的声音。AI 素材四类几乎全覆盖：脚步、衣物、手/皮肤、道具。
2. **按类批量录/选**：先全部脚步、再衣物、再道具，不要按镜头跳着录。
3. **对齐接触第一帧**：声音第一个可见波形尖峰落在接触出现的第一帧，不是动作开始帧；脚步通常要比可见接触早 1–2 帧才自然，逐帧挪着听，不要只信波形。
4. **压到刚好能听见**：每条拟音轨拉到对白下「刚能察觉」为止。拟音被注意到就是失败，被感受到才是成功。
5. **情绪进脚步**：生气步子重、潜行步子轻且间隔长；地面变化（瓷砖→碎石）脚步声必须跟着变。

逐镜自查清单（AI 短剧/混剪通用）：落脚、转身衣物、坐下/起身布料、开门关门、放杯/拿物、翻页/拆包装、拉链纽扣、头发甩动、吞咽呼吸、道具碰撞。缺一项，人物就飘一分。

### 2.5 AI 生成音效的边界

文本生成音效（ElevenLabs SFX 等）几秒出多条变体、可做视频转声音、付费档商用授权；但多源评测指出其弱项正是拟音的命门——自然节奏与不规则感，脚步连贯性、接触同步仍需人工挑条逐帧对。定位：生成补素材池，不替代 spotting 与对齐。

## 3. 音效处理与变形

### 3.1 叠层：一声不够，三层分工

单音效太薄。叠层原则：每层占不同频段或不同角色——瞬态层（attack，咔哒/脆响）、体量层（body，闷响/主体）、尾巴层（tail，混响/空间）。Hit 三层叠（高频 crack+中频 thump+低频 rumble）part5 已收。拟音叠层可至 3–5 层：直接落脚+低频闷响+质感层（碎石咯吱）+环境尾巴。分频手法：高层高通 200–300Hz、低层低通 4–6kHz，各占频段不打架；一层 attack 切到 0ms、另一层留 30–80ms 起音差，叠出来是「设计感」而不是「双份」。

### 3.2 变调 Pitch

- 降调变厚重（whoosh 降调、impact 降调）、升调变轻快/卡通。变 3–7 半音是安全区，超一个八度瞬态基本毁掉。
- 同款音效重复使用时微变调 ±1–2 半音+微变时长，耳朵就不容易认出是同一条。
- 本地：ffmpeg `rubberband=pitch=<倍率>`，注意 pitch 是**倍率不是半音**：升 n 半音倍率=2^(n/12)，如升 2 半音≈1.122、降 3 半音≈0.841。网上不少教程误写半音，照抄会变出怪声。
- `asetrate`+`aresample` 是变速变调一体（磁带式），适合复古/怪兽声，不适合保真变调。

### 3.3 混响与空间

- 混响决定「在哪」：小房间短尾、大厅长尾、户外几乎无尾。音效混响必须与画面空间一致，室内戏配大厅混响立刻出戏。
- 参数起点：人声/音效发送式混响 decay 0.5–1.5s 亲密、2s+ 空旷；pre-delay 20–60ms 让干声先站住；混响返回高通 200–400Hz、低通可压到 2–4kHz 防糊。
- 本地 ffmpeg 无真混响器：`aecho` 是离散回声（delays/decays 列表），只能近似 slapback/空间感，多抽头小衰减可凑粗糙房间尾；真混响需卷积（`afir`+脉冲响应文件）或外部处理，画布里标注为近似。

### 3.4 反转 Reverse

- 反转镲/反转 whoosh=蓄力上扬，峰值压落点；反转人声混响尾巴垫原声下=幽灵氛围层（做法：降八度+延迟+约 3s 混响→渲染→反转→压低垫底）。
- 本地 `areverse` 需整段缓冲内存，长片段先 `atrim` 再反转。

### 3.5 拉伸 Stretch

- 拉长 150–200% 做氛围垫/慢动作声；极端拉伸（PaulStretch 式频谱模糊）把短声变长氛围层，瞬态会被抹掉，只适合垫底不适合卡点。
- 本地 `rubberband=tempo=<倍率>` 变速不变调（tempo>1 变快变短）；`atempo` 是 WSOLA 式，简单但音质弱于 rubberband。transients=crisp 保打击感、smooth 保氛围。

### 3.6 帧对齐细节

- 24fps 一帧约 42ms，音效晚两帧就出戏；先剪掉音效文件头部静音，让第一个采样就是声音开始。
- 有蓄力过程的音效（滑哨落下接 bonk、riser 接 impact）：把**结尾事件**对接触帧，蓄力段往前铺，不要把文件起点对切点。
- impact 峰值压切点或提前 1–3 帧（5–15ms）更跟手（part11/24 已收）；脚步早 1–2 帧（§2.4）。
- 每个音效头尾加 3–10ms 微淡化防咯噔声；环境循环用交叉淡化不用硬接。

## 4. BGM 选曲与剪歌

### 4.1 选曲（补 part5 未尽）

- 先拆结构再填画面（part5 铁律）：前奏/主歌/build/drop/尾奏，drop 堆最强素材。
- 情绪档位参考：悬念开场 BPM 60–80 低沉垫底、推进段 90–110 行进感、揭晓前 2–3 秒上行音阶托起。
- 有旁白不用带歌词 BGM；先听副歌确认无人声（part5）。
- 入库登记 BPM、调性、是否有人声、留白段位置（part5），本篇加登记：小节网格起点（第一强拍时间）、可用 loop 段（起止小节）、自然结尾位置。

### 4.2 段落剪辑剪歌

- 一首 3 分钟歌剪成「开场垫底+中段行进+揭晓+片尾」四段垫四个叙事节点，多余删掉不心疼；段间 0.3s 左右交叉溶解防接缝「啪」声，头尾 0.5–1s 淡入淡出。
- 剪点落在小节线/乐句尾，不要落在任意秒；换歌两法：情绪延续用 1–2 小节等功率交叉淡化（120BPM 时 2–4s），换场景用强拍硬切并与画面切点对齐，两边各加几帧微淡化。
- 交叉淡化发糊多半是低频打架：出歌低频渐切（动画 EQ 高通）或缩短重叠。
- 两首歌衔接选曲先行：BPM 接近或成倍（70 与 140 同脉冲）、调性相同或近关系调，衔接成功率大半在选曲不在手法。

### 4.3 无缝 Loop

- 原理：切整数小节（4/8/16 小节），起止点和声、配器、能量匹配，末和弦能resolve 回首和弦；段落本身不重复，交叉淡化也救不了，换段。
- 4/4 拍一小节时长=240÷BPM 秒；以采样为单位切，不用秒（四舍五入误差累积成可听漂移）。
- 接缝法：把 loop 终点之后自然延续的音频（含混响尾）等功率交叉淡化折进 loop 头部，这样回绕时是「终点前→终点后」的原始连续音频。干、鼓重的素材交叉淡化 10–30ms（48kHz 下 480–1440 采样）；太长抹糊鼓点，太短咔哒，咔哒就挪到强拍附近过零点或加长淡化。
- 混响尾是接缝最大破绽：跳回段头时尾巴戛然而止，折尾法正是治这个。
- 填时长用整乐句重复，不拉伸整曲；从结尾倒推：先把自然结尾的最后一击对准画面关键时刻，再往前用 loop 段补齐。结尾是「作曲出来的」不是淡出来的，能不用淡出收尾就不用。
- 导出 loop 用 WAV/OGG 不用 MP3（MP3 头部填充破坏 loop 点）。

### 4.4 变调/变速适配

- BGM 与画面时长差一点：优先剪小节，其次微变速。变速 ±2–3% 耳朵基本无感；再大就剪段。
- 两首歌调性差 1–2 半音可变调对齐，超 3 半音音色发怪，换歌。
- 本地 `rubberband=tempo/pitch`（倍率换算见 §3.2）；保鼓点用 transients=crisp。

### 4.5 版权曲库

免费层：Pixabay Music（免署名可商用、量大质参差、英文标签搜）、Mixkit（Envato 运营、人工精选、电影感）、Incompetech（Kevin MacLeod，CC BY 4.0 需署名：曲名 by 作者（网址），CC BY 4.0）、Free Music Archive（逐曲授权）、YouTube 音频库（仅限本平台）、耳聆/爱给（国产，逐条核；爱给未标注档仅限个人学习，part18 已警示）。

付费订阅层：Epidemic Sound 与 Artlist 入门档约 $9.99/月（年付）量级；关键差异在授权范围不在价格——入门档多限自有频道、每平台 1 个变现频道，客户活/付费广告/投流需 Pro 档；Epidemic Creator 含自有频道赞助与加热、Artlist Social 不含商业/品牌活（口径各源略有出入）。订阅期内发布的作品取消后通常仍保留授权，新用需续订；账号需绑定/白名单才覆盖。抖音/剪映曲库授权多限本平台，跨平台发布前翻条款。纪律不变：授权台账+下载时截授权页（part18）。

## 5. 人声处理进阶

处理顺序：高通→降噪→去混响→EQ（先切后提）→去齿音→压缩→响度归一。顺序反了互相放大毛病（如先压缩再降噪=把噪声一起抬）。

### 5.1 降噪

- 降 6–10dB 通常去掉最恼人噪声又不产生水声/漩涡伪影；过量降噪的「水下声」比原噪声更业余。
- 本地：`afftdn`（FFT 降噪，nr 默认 12、nf 默认 -50dB）适合稳态底噪；`arnndn`（RNN 语音降噪，需外挂模型文件）适合人声。先高通 80Hz 再降噪。
- 呼吸声：剪辑时压低 -6～-12dB 而不是全删，全删人声变机器人。

### 5.2 EQ 频段表

| 频段 | 内容 | 典型动作 |
|---|---|---|
| 20–80Hz | 轰隆、喷麦 | 高通 70–120Hz（男声约 80、女声约 100 起步，12–18dB/oct） |
| 100–200Hz | 近讲轰鸣、男声厚度 | 轰则 -2～-4dB |
| 200–500Hz | 浑浊/盒子感 | 窄切 -2～-4dB，Q 1–2；扫频法：+6dB 窄带扫 150–400Hz 找最闷点再转切 |
| 400–800Hz | 盒子/房间感 | -2～-3dB |
| 800Hz–1.5kHz | 鼻音 | 窄切 -1～-3dB |
| 1–4kHz | 清晰度/辅音 | 核心区，3kHz 附近宽提 +2～3dB 加穿透 |
| 2.5–5kHz | 存在感/刺耳 | 提 +1～3dB 宽带；刺耳则动态 EQ -2～-4dB |
| 5–10kHz | 齿音 s/sh/ch | 去齿音器管，不要静态切 |
| 10–16kHz | 空气感 | 去齿后高架 +1～4dB（10–12kHz 起） |

本地 `equalizer=f=频率:width_type=o:width=带宽:g=增益`、`highpass=f=80`、`lowshelf/highshelf` 均有。

### 5.3 压缩

- 自然人声 2:1–3:1，流行/口播可至 4:1–5:1；增益衰减目标峰值 3–6dB。
- Attack 10–20ms（抓住辅音瞬态又不杀它）、Release 50–250ms（源间有出入：对白向 50–80ms 防抽吸，清晰度向 100–250ms 让衰减呼吸；口播取 100ms 起步听抽吸感）。
- 双压缩进阶：第一台快压缩抓峰（4:1–8:1、attack 1–5ms、衰减 3–5dB），去齿音夹中间，第二台慢压缩整句电平（2:1–4:1、attack 10–30ms、release 100–300ms、衰减 2–4dB）。
- 阈值设在会话电平稍上（如 -18～-22dBFS 起步），以衰减量表为准不以阈值数字为准。
- 本地 `acompressor=threshold=0.125:ratio=3:attack=15:release=150`（threshold 是线性值 0–1，0.125≈-18dB）。逐句电平差大时先手动 clip gain/音量自动化，压缩不替代剪辑。

### 5.4 齿音

- 齿音在 5–10kHz（男声 4–7k、女声 6–9k 常见），去齿音器只在齿音出现时动态压该频段 2–6dB；压过头变大舌头。
- 顺序：第一台压缩之后（压缩会抬齿音）、饱和/空气感提升之前。
- 本地 `deesser=i=强度:m=最大量:f=频率`（均为 0–1 归一参数，非 Hz；s=e 可 solo 听齿音段调参）。

### 5.5 房间混响消除

- 工具：iZotope RX De-reverb/Dialogue Isolate、Waves Clarity Vx、DaVinci Resolve Voice Isolation；从 50% 强度起、干湿偏湿 60–70% 保自然，短段对比原声，过量变不自然的干。
- 无插件土法：切 400–600Hz 盒子频段减轻房间感（治标）。
- 本地 ffmpeg 无真去混响：afftdn/arnndn 只能压底噪，压不了反射尾；画布里标注「房间混响需外部工具或重录」，不要假装能修。
- 预防大于治疗：近讲、衣柜录、关自动增益（part18 收音规范）。

## 6. 声音设计情绪

### 6.1 静默

- 原理是对比：持续声被大脑过滤（空调声听不见），突然抽空制造感知落差；静默不是「没声音」，是「抽掉预期」。
- 四个档位：①全静音（异常感，休克/解离/耳鸣 POV）；②只抽音乐留环境拟音（现实落地）；③整体压低不停（世界远去、内心抽离）；④只留单一声音（心跳/呼吸/低频，极强聚焦）。
- 用法：爆炸瞬间抽声只留低鸣再猛然回来；金句前后留白孤立台词；段落转折作边界；结尾抽掉音乐环境只留画面留余韵。重拍/揭示前抽真空 0.2–0.5s（part22 已收）；完全静默 2–5s 相对安全是单源说法，短视频慎用长静默。
- 静默要预先规划，事后很难加——它做的是「少做一点」。

### 6.2 耳鸣

- 爆炸/重击后主观听觉简写：细正弦高音+其余声音闷而远。关键不在音本身，在「其他声音被闷住」——低通全场+耳鸣音浮起=进入人物脑内。
- 本地：`sine=frequency=6000` 一类高频正弦（具体频率按听感 4–8kHz 试，音量务必低，刺耳伤耳）+ 全场 `lowpass` 闷化，耳鸣音淡入淡出。时长克制，几秒内收。

### 6.3 心跳与呼吸

- 心跳=主观视角信号：观众听见心跳就是进了人物体内。静息约 1 次/秒双连跳、恐惧约 2 次/秒、狂奔更快且双连跳糊成鼓点；无胸腔共鸣就像底鼓采样，要带低频体量。
- 加速心跳+呼吸变急=恐慌升级；心跳减速减弱至停=死亡/昏迷；监护仪滴声是体外视角，与心跳互切=视角切换。
- 本地合成：低频正弦短促包络双连跳可凑（`sine`+`afade` 包络拼接），质感不如素材库，优先用授权素材。

### 6.4 低频压迫与次声

- 低频 drone/次声绕过理智直接作用自主神经，恐怖片常用（《遗传厄运》声音设计研究：次声、Shepard 音调、静默、身体声共同制造恐惧）。
- Shepard 音调=无限上升错觉，紧张蓄力不落地的利器。
- 现实约束：手机扬声器放不出真次声，低频压迫在手机端要靠 60–120Hz 可闻低频+画面配合，纯次声设计对手机观众等于没做。耳机/电视端才吃这套，设计时想清播放设备。
- 低频音量克制：压迫感来自持续与对比，不是音量拉满；与人声同在时低频让位。

### 6.5 主观听觉工具箱

闷化低通=脑震荡/醉酒/解离；耳鸣=创伤；呼吸心跳=亲密或恐慌；画外声（尖叫、枪声、引擎）=扩展画外空间，省镜头；环境声缺失（该有风声却没有）=不安预兆。声音先于画面给情绪（低鸣先于鬼屋出现）。

## 7. 本地 ffmpeg 等价表（2026-12-14 本地实查滤镜存在）

| 需求 | 滤镜 | 关键参数/坑 |
|---|---|---|
| 变调/变速 | `rubberband` | pitch/tempo 均为倍率，半音换算 2^(n/12)；transients=crisp/smooth |
| 磁带式变速变调 | `asetrate`+`aresample` | 一体变化，复古怪声 |
| 反转 | `areverse` | 整段缓冲，先 atrim |
| 回声/伪空间 | `aecho` | in_gain/out_gain/delays/decays；非真混响 |
| 真混响 | `afir`+IR 文件 | 需脉冲响应素材，未实测 |
| 降噪 | `afftdn` / `arnndn` | 前者 FFT 稳态噪，后者 RNN 需模型文件 |
| 去齿音 | `deesser` | i/m/f 均 0–1 归一，s=e solo 齿音 |
| EQ | `highpass/lowpass/equalizer/lowshelf/highshelf` | equalizer width_type=o 以倍频程计宽 |
| 压缩 | `acompressor` | threshold 线性 0–1（0.125≈-18dB） |
| BGM 闪避 | `sidechaincompress` | 人声作 sidechain，part5/11 已有 |
| 交叉淡化 | `acrossfade` | curve=qsin 近似等功率；nb_samples 按采样精确 |
| Loop | `aloop` | start/size 以采样计，配 §4.3 折尾法 |
| 合成耳鸣/心跳/噪音床 | `sine` / `anoisesrc` | anoisesrc color=white/pink/brown；粉噪更像雨/风底 |
| 定位/声像 | `pan` / `adelay` / `haas` | whoosh 左右扫用 pan 自动化需分段拼 |
| 响度 | `loudnorm` | I=-14:TP=-1，两遍法更准（part5） |
| 限幅 | `alimiter` | 母带收尾防真峰值 |

## 8. 画布音效包建议（进「高级」，不动首屏）

1. **音效库面板**：按 §1.2 九类（UI/转场/冲击/环境/拟音/卡通/反应/故障/魔法）浏览，条目显示时长与峰值位置；只内置 CC0/自备授权素材，授权字段必填，无授权不入库。
2. **一键对齐**：音效拖到切点/接触帧时按登记的峰值位置自动吸附（impact 峰值压切点、脚步早 1–2 帧可调），不是按文件起点对齐。
3. **拟音清单生成器**：按分镜动作标签（走/坐/开门/拿物/转身）自动生成 spotting 清单与缺项提醒，AI 短剧每镜出清单，缺拟音标黄。
4. **变形三键**：变调（半音滑杆，内部换算倍率）、反转、拉伸（tempo 倍率），渲染走任务桥 ffmpeg rubberband/areverse；混响标注近似（aecho）不冒充真混响。
5. **BGM 剪歌台**：登记 BPM/小节起点后，段落按小节吸附剪切、loop 段标记+折尾交叉淡化自动算采样、换歌等功率交叉淡化 1–2 小节预设、变速 ±3% 内微调滑杆。
6. **人声修音链预设**：高通 80Hz→afftdn 轻降噪→EQ 切浑浊提存在→deesser→acompressor 3:1→loudnorm -14，一键套用参数可调；去混响明确标注本地不支持、需外部工具。
7. **情绪声预设**：抽真空（静默 0.3s）、耳鸣 POV（低通+高频正弦）、心跳加速、low drone 压迫（标注手机端效果打折），各带时长/强度两参数。
8. **密度护栏**：强调音效计数（同款连用警告、每分钟过密警告），与 part24 转场密度护栏共用一套。

## 来源

- UCS 分类与库规模：https://www.prosoundeffects.com/libraries/master-library ；https://www.ucs-finder.com ；https://bigsoundbank.com/categories.html ；https://audiocomposer.io/blog/organize-sound-effects-library/
- 中文音效分类/九类库：https://www.wanxiangyundang.top/read/video-editing-guide/ve-jy-audio ；https://chatcut.io/zh/docs/changelog/2026-11-30-music-sound-libraries-curated-effects-smb-source-io ；https://2048ai.net/69a1207054b52172bc5de23d.html
- 拟音三遍与戏法：https://www.dfirentals.com/news/what-is-foley-how-movie-sound-effects-are-made ；https://krotos.studio/blog/foley-sound-design ；https://audioscene.org/article/mastering-foley-editing-techniques-for-immersive-soundscapes-in-film/
- AI 片拟音流程：http://unhindered.ai/news/foley-pass-ai-clips-sync-hand-sounds-to-picture ；https://soprompts.com/wiki/foley
- 卡通音效套件与帧对齐：https://sheetsound.com/sound-effects/cartoon-sound-effects ；https://sfxloom.com/blog/cartoon-sound-effects-for-animation ；https://motionarray.com/learn/royalty-free-music/cartoon-sound-effects/
- 叠层/变调/拉伸：https://www.raffertylighting.net/how-to-make-something-unique-fl-studio/ ；https://www.instagram.com/reel/DVbvaLxEioh/
- BGM 剪歌与免费曲库：https://www.i8329.cn/news/zuo-tan-suo-fa-xian-lei-ke-pu-shi-pin-zhao-bu-dao-he-shi-de-bei-jing-yin-le-ban-quan-wen-ti-you-rang.html
- 无缝 loop 与换歌：https://hackernoon.com/how-to-turn-an-ai-generated-track-into-a-seamless-game-loop-with-ffmpeg-godot-unity-and-web-audio ；https://www.skillveris.com/blog/looping-generated-music-for-video-backgrounds ；https://everysong.app/blog/transition-between-songs-in-a-video
- 版权订阅二手汇总（付费前查官网）：https://tallyterms.com/blog/music-licence-subscriptions-for-creators ；https://oktorun.ai/guides/epidemic-sound-artlist-license-creators
- 人声处理：https://audioscene.org/article/techniques-for-achieving-clear-dialogue-in-film-and-video-post-production/ ；https://wefixsound.com/blog/how-to-improve-voice-clarity-audio ；https://mixinggpt.com/blog/mixing-vocals-cheat-sheet-eq-compression-effects ；https://newgoataudio.com/cheatsheets/vocal-chain
- 声音情绪：https://www.academia.edu/110539977/The_sound_of_evil_How_the_sound_design_of_i_Hereditary_i_manifests_the_unseen_and_triggers_fear ；http://www.curzon.com/journal/sound-of-metal/ ；https://www.nadou.ai/blog/blog-1xmliut ；https://mirli.app/sfx/heartbeat/
- ffmpeg 滤镜：本地 `ffmpeg -filters` 与 `-h filter=<名>` 实查（2026-12-14）；文档镜像 https://ayosec.github.io/ffmpeg-filters-docs/8.1/Filters/
- social.search 本轮无中文相关结果，未采用。

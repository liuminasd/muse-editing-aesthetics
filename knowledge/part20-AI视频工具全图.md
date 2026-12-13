# part20 AI视频工具全图（剪辑向，2026-12-14）

> 用途：仰止用 AI 生成图片/视频做短剧与混剪，选工具先看这页。口径：=多源一致或引官方页面/文档摘录；=由规格推导的使用建议；=单源、促销价、口径冲突，付费前必须去官方结算页复核。价格变化极快，本文数字均带核对时点，**不是购买承诺**。仰止约束：大陆居住、身份证 KYC、无本地 GPU、买订阅先看首付现金、月付优先不预付长周期。

## 0. 一页结论

- **主力（国内二选一，先免费档实测再付费）**：即梦 Seedance（中文提示词、首尾帧、多参考、与剪映同生态）或可灵 Kling（主体锁定、智能分镜、运镜控件）。短剧角色一致性优先试可灵全能参考/主体；一条多参考+长镜头优先试即梦。
- **备选**：Vidu（多主体参考 1–7 张、16 秒、原生带声，系列角色不串角）；海螺 MiniMax H3（15 秒 2K、原生立体声、按秒便宜，抽卡率需实测）。
- **海外只在特定镜头用**：Runway（导演式运镜+References，但 720p 级、美元订阅）；Luma（多关键帧≤16、HDR/EXR，贵）；Pika（Pikaframes 多关键帧转场、风格化特效，画质非第一梯队）；Veo 3.1（8 秒封顶、原生音频、Lite/Fast 按秒便宜，访问与支付门槛另算）。
- **Sora 类：别再规划**。Sora app 2026-04-26 关闭、API 2026-09-24 关闭，任何「Sora 充值/代充」都先按诈骗嫌疑处理。
- **本地路线**：本机无 GPU 不装整套。真要本地，先云 GPU/Kaggle 试 Wan 2.2 TI2V-5B（ComfyUI 卸载下 8GB 显存可跑 720p）或 AnimateDiff（6–8GB、风格化）；14B/Hunyuan 满血要 16–24GB+，买卡前先算抽卡成本对比订阅。

## 1. 总览表

| 工具 | 首尾帧 | 参考图/一致性 | 运镜控制 | 时长/分辨率 | 价格口径（出处时点） | 适合仰止 |
|---|---|---|---|---|---|---|
| 可灵 Kling 3.0系 | 有，首尾各1 | 参考图≤6–7张、主体锁定、全能参考 | 提示词+部分版本 Camera Movement 六基础运镜 | 3–15s，720p–4K | API 约 $0.0882/s 起（3.0档，第三方文档汇总官方价）；国内会员黄金¥554/年起（2026-10页面摘录） | 短剧主角跨镜、智能分镜多镜头 |
| 即梦 Seedance 2.5 | 有 | 参考图≤30、视频≤10、音频≤10（方舟文档口径） | 中文提示词写运镜；智能多帧/Agent | 最长30s连贯直出，720p为主档 | 720p带参考视频约¥0.24–0.43/s（会员档+首季折扣摘录）；免费每日约66积分（2026-04实测转述） | 中文短剧、长镜头、多素材参考、剪映衔接 |
| Runway Gen-4/4.5 | Gen-4以图为首帧；尾帧能力版本相关 | References≤3图锁角色/物体/风格（生图侧） | 导演式 pan/tilt/zoom/dolly/orbit+Motion Brush | 5/10s（4.5为2–10s），720p级24fps，可放大4K | Standard $15/月（年付$12）625积分；Gen-4/4.5 12积分/s、Turbo 5–6积分/s（2026-10/11官方页摘录） | 电影感运镜镜头、角色参考生图 |
| Pika 2.5/2.2 | Pikaframes 2–5关键帧 | Pikascenes 场景成分（角色/物体/背景） | 以提示词为主，控件弱 | 原生5–10s，Pikaframes链至约25s，≤1080p | 套餐口径冲突：2026-07为Standard $8/月年付700积分，2026-10为Starter $10/Creator $35；fal API Pikaframes $0.04/s@720p | 关键帧转场、风格化特效、快速草稿 |
| Luma Ray3系 | 首尾帧+多关键帧≤16 | 角色参考、表情跟踪≤8脸（Ray3.2宣称） | 关键帧定机位路径、运镜词表 | ≤20s，1080p，HDR/EXR | Plus $30/月10000积分，Ray3.2 1080p 400积分/5s（2026-09官方页摘录） | 分镜时序精确、HDR后期流程 |
| Vidu Q3 | 有首尾帧 | 参考1–7张，多主体一致性招牌，可存角色档案 | 官方宣称 camera control，细节未深挖 | ≤16s，≤1080p，原生带声多说话人 | Standard约$10/月800积分；API Q3 Pro 1080p约$0.12/s、Turbo约$0.065/s（2026-06/11摘录）；失败也扣积分 | 系列短剧固定角色/产品、多人对白 |
| 海螺 MiniMax H3 | 有首尾帧 | 全能参考≤9图+3视频+3音频 | 提示词为主 | 4–15s，768p/2K重画，原生立体声 | API 768p $0.08/s、2K $0.13/s；国内基础65元/月起（2026-10摘录） | 性价比抽卡、带声成片、广告产品 |
| Veo 3.1 | 有首尾帧 | 参考图≤3（Lite不支持） | 提示词+参考图/轨迹工具 | 4/6/8s固定档，720p–4K，原生音频 | 官方按秒：Lite $0.05@720p、Fast $0.10、Standard $0.40（2026-11官方页摘录） | 8秒内高质量带声镜头 |
| Sora 2 | 已停服 | Cameo同意制（历史） | — | 历史≤20–25s/1080p | 历史API $0.10–0.70/s，已不可买 | 不用 |
| ComfyUI本地 | Wan FLF2V原生首尾帧 | IPAdapter/SparseCtrl/LoRA | ControlNet/运镜LoRA/关键帧 | Wan5B 720p约5s；AnimateDiff 2–4s | 软件免费，成本=GPU；Wan5B 8GB显存可跑、Hunyuan1.5最低14GB卸载 | 无限抽卡、风格化、隐私素材 |

## 2. 逐家要点（剪辑视角）

### 可灵 Kling
- 工作流共识：先 AI 生图锁首帧，视频阶段提示词只写「主体动作+镜头运动」，一次一种运镜、加「缓慢」更稳。
- 智能分镜：15 秒内写分镜脚本一次出多镜头；全能参考上传角色图/短视频锁主体，跨镜不变脸不变装是其短剧卖点。
- 注意：参考图超过 2 张时不能再指定尾帧（API 口径）——首尾帧锁转场与多参考锁角色要二选一规划。
- 4.0 规格（30s、多关键帧≤10、全能参考≤15项）为官方公布未全量上线口径，不按 4.0 做生产计划。

### 即梦 Seedance
- 与剪映同生态、中文提示词≤500字建议、首尾帧宽高比不一致以首帧为准裁尾帧。
- 真人脸参考受限：方舟口径不支持直接上传真人人脸参考图/视频，走预置虚拟人像/授权素材/本人分身校验。做真人短剧先确认这条，别拿真人照片硬传。
- 排队与涨价是已知抱怨；高峰期把生成排到非高峰、草稿用 Flash 档。

### Runway
- 定位是「镜头制造机」不是场景制造机：5/10 秒一镜，成片靠剪辑拼。无原生音频，对白音乐后期加。
- 成本算例：Standard 625 积分 ≈ 10 条 5 秒 Gen-4.5 或约 20–25 条 Turbo 草稿；先 Turbo 验镜头、再 4.5 出成片。
- 大陆支付/访问门槛未在本轮核实，订阅前先确认付款方式与可用性，别先年付。

### Pika / Luma
- Pika 强在 Pikaframes 多关键帧补间与 Pikaffects 风格化变形，适合转场与趣味特效；写实短剧主力不选它。
- Luma 强在多关键帧定时序与 HDR/EXR，适合分镜驱动广告；Plus $30/月只够约 25 条 5 秒 1080p 成片，抽卡贵。

### Vidu / 海螺
- Vidu 参考一致性与 16 秒原生带声对短剧友好；但失败扣积分不退款，先 5 秒小样再拉长。
- 海螺 H3 按秒价在第一梯队里偏低、2K 是 768p 重画而非原生 2K；先用便宜档打草稿、成片档出终版。国内/海外账号价格分开。

### Veo / Sora类
- Veo 3.1 规格硬：时长只有 4/6/8 秒，1080p/4K 与参考图模式锁 8 秒；延长每次+7 秒（720p）。适合单镜精品，不适合长叙事直出。
- Sora 已停服；同类替代看 Veo/可灵/即梦。凡声称能开 Sora 的渠道先核实主体与退款。

### ComfyUI 本地（AnimateDiff / Wan / Hunyuan）
- AnimateDiff：SD1.5 生态，6–8GB 显存，2–4 秒风格化，LoRA/ControlNet/IPAdapter 可控性最强，画质低于专用视频模型。
- Wan 2.2：TI2V-5B 是本地甜点，ComfyUI 卸载下 8GB 显存跑 720p/24fps；A14B 满血官方脚本口径显存需求极高，靠量化/卸载降门槛。原生首尾帧节点是开源侧优势。
- HunyuanVideo 1.5：8.3B，480/720p 5–10 秒，最低 14GB（卸载）、720p 瞄准 24GB；许可证为腾讯社区许可且排除部分地区，商用前读许可证。
- 本机无 GPU：本地路线=云 GPU 按时租用先验证出片率，再决定买卡；别为「免费」先买硬件。

## 3. AI配音 / 数字人 / AI字幕

- **纯配音**：ElevenLabs 按字符积分，Starter $6/月 30000 积分、Creator $22/月含专业声音克隆（2026-11官方页摘录）；中文情感与多音字必须逐句试听。国内先试剪映文本朗读/音色克隆，免费档够用再外购。
- **数字人口播**：HeyGen Creator $29/月（年付$24）600积分、单条≤30分钟、口型同步；Synthesia 偏企业培训。剪映数字人+智能剪口播是国内低成本路线，价格口径各渠道不一，以账号结算页为准。
- **AI字幕**：剪映智能字幕识别+批量改样式是默认解；本地 whisper/whisperX 做词级时间戳支撑逐字高亮（见 part11）。字幕准确率宣传数字（如>98%）为导航站口径，专有名词与方言必须人工校对。
- **边界**：克隆他人声音/形象必须授权；数字人带货要标 AI 生成；口型同步不等于可冒充真人背书。

## 4. 换脸类合规边界（只报边界，不给冒充教程）

- 民法典第1019条：不得利用信息技术伪造等方式侵害肖像权，未经同意不得制作/使用/公开他人肖像；声音保护参照肖像权（第1023条）。
- 人脸/声纹属敏感个人信息（个保法），处理需单独同意；深度合成规定要求人脸/人声编辑功能提示使用者告知被编辑个人并取得单独同意。
- 2025-09-01 起《人工智能生成合成内容标识办法》：发布生成合成内容应主动声明并使用标识功能，不得恶意删除/篡改标识。与技能铁律 GB 45438-2025 显式标识一致。
- 实操红线：只用本人或书面授权形象/声音；不做名人/素人冒充、不做虚假背书带货、不去标识；授权写清用途/品类/期限/地域。

## 5. 选型建议（给仰止）

1. **主力**：即梦与可灵各用免费额度同题实测一周——同一分镜（首尾帧+角色参考+一句对白）比出片率、一致性、排队、单条实际扣费，胜者月付入门档，不年付。
2. **备选**：Vidu 补多角色一致性与长镜头；海螺补低价带声抽卡。两者都先小样后拉长，失败扣费规则先看清。
3. **海外**：只为特定镜头临时开月付（Runway 运镜、Luma 多关键帧、Veo 带声精品镜），用完即停；付款/访问未核实前不预付。
4. **本地**：云 GPU 试 Wan 2.2 5B + AnimateDiff 两条线，记录每条可用镜头成本；低于订阅单价且量大再谈买卡。
5. **剪辑衔接**：生成只出镜头，结构/卡点/转场/调色/字幕仍走画布与本地 ffmpeg；首尾帧锁转场、参考图锁角色、提示词一次一种运镜（part9）。

## 来源（节选，均为检索时点页面）
- 可灵：https://hop-base.com/zh-cn/docs/media/kling ；https://www.dbyun.net/tutorial/9433 ；https://www.alyyhw.com/31497.html
- 即梦：https://biegao.ai/jimeng-seedance-2-5-web-how-to-use/ ；https://ylem.si/zh/products/dreamina/
- Runway：https://fluxnote.io/blog/runway-gen-4-guide-2026 ；https://geroundtable.com/runway-gen4-guide/
- Pika：https://skillmd.com/skills/calesthio/pika-video ；https://quantslant.com/pika-ai-review-pricing-models/
- Luma：https://stack.liuhuo.org/en/discover/luma-dream-machine
- Vidu：https://yumebox.cc/models/vidu ；https://aipedia.wiki/tools/vidu/
- 海螺：https://ylem.si/zh/products/hailuo/ ；https://adtestbench.com/tools/hailuo/
- Veo：https://aliteq.com/veo-3-1 ；https://www.layer3labs.io/comparisons/seedance-vs-veo
- Sora停服：https://superprompt.com/blog/openai-sora-2-complete-guide ；https://bestbots.com/sora-review
- 本地：http://pixelrope.com/blog/local-ai-video-generator ；https://oneplaceforai.com/learn/lesson/video-generation-landscape
- 配音数字人：https://biegao.ai/heygen-elevenlabs-price-comparison-short-video-voiceover/ ；https://voxislive.com/zh/best-ai-dubbing-software
- 合规：https://www.vlaws.cn/show.aspx?id=27096&cid=36 ；https://www.thebridges.ai/post/china-rules-for-synthetic-media-and-digital-humans-and-what-they-mean-for-likeness-in-campaigns

> 来源质量声明：本轮以「引官方页面/文档的二级整理」为主，未逐家登录官网结算页复核；凡价格与促销均按处理，付费前以官方页面为准。社交检索对中文工具话题产出低，未作依据。

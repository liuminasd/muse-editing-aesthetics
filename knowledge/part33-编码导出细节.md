# Part 33 · 编码与导出细节（往死里抠）

> 定位：part18 已给交付规格基础，本篇抠编码层参数。标注规则：=官方文档/多源一致/本地实测；=工程经验推导；=SEO 口径或单源说法，只借结构不引数字。social.search 本轮无中文结果，已如实标注；中文 SEO 站（databrush/lunxiao 等）数值一律降级。
> 本地环境：ffmpeg 8.1.2，编码器实查齐全 libx264/libx265/libsvtav1/libaom-av1/prores_ks/aac。

## 0. 总原则（先记这五条，其余都是展开）

1. **上传文件 ≠ 观众看到的文件**。平台必转码，导出目标是「给转码器的输入规格」不是「本地最好看」。
2. **代际损失只增不减**：每次有损重编码都把上代伪影当真细节再花码率保它，第二代损失明显大于第一代；分发前超过两代有损编码是流程设计错误，不是参数问题。文件拷贝/remux（换容器不重编码）零损失。
3. **母版与分发版分离**：母版近无损归档，所有平台版从母版压，绝不用平台下载件/已压 MP4 再加工。
4. **码率给足但不过量**：略高于平台目标有助于转码保留细节，超过约两倍无额外收益只增上传时间。
5. **标签写对比参数调对更重要**：色彩三标签（primaries/transfer/matrix）+ range 写错或缺失，播放器按错规格解码，颜色直接偏，参数再好也救不回。

## 1. 编码器选择：H.264 / H.265 / AV1

| 编码 | 同画质码率（H.264=100） | 编码耗时 | 解码兼容 | 定位 |
|---|---|---|---|---|
| H.264/AVC | 100 | 1× | 几乎全设备 | 上传分发默认 |
| H.265/HEVC | 约 50–70（省 30–50%） | 约 2–5× | 苹果/多数安卓可，Windows/非 Safari 浏览器不可靠 | 自存压缩、HDR/B站杜比、4K 上传可选 |
| AV1 | 约 40–55（省约 45–60%，比 HEVC 再省约 20%） | SVT-AV1 约 1.5–4×，libaom 慢速档 20–60× | 新 Chrome/Edge/Firefox/安卓10+，苹果仅新硬件 | 平台内部分发编码，创作者上传不首选 |

细节抠点：
- 实验室省码率 ≠ 生产省码率：生产预设下 AV1 实际省约 30–40%（对 H.264）、15–25%（对 HEVC），50% 是慢速档实验室数字。别拿 50% 做体积预算。
- 单条小样本实测 HEVC 只省约 17%、AV1 省 33–41%——内容类型影响巨大，运动越复杂新编码优势越小。结论：**省多少取决于内容，不取决于宣传**。
- 仰止场景决策：上传一律 H.264（平台转码链最成熟、变量最少）；本地归档母版 ProRes/高码率 H.264；自存备份想省空间用 HEVC CRF；AV1 只在明确目标平台支持且愿付编码时间时用，本机无 GPU 不跑 libaom 慢速档。
- HEVC 上传注意 tag：MP4 里需 `-tag:v hvc1` 才被苹果系正确识别。

## 2. 码率 × 分辨率 × 帧率对应表

### 2.1 YouTube 官方推荐（上传输入规格）

SDR：

| 分辨率 | 24/25/30fps | 48/50/60fps |
|---|---|---|
| 720p | 5 Mbps | 7.5 Mbps |
| 1080p | 8 Mbps | 12 Mbps |
| 1440p | 16 Mbps | 24 Mbps |
| 2160p | 35–45 Mbps | 53–68 Mbps |
| 8K | 80–160 Mbps | 120–240 Mbps |

HDR：1080p 10/15 Mbps、1440p 20/30、2160p 44–56/66–85。官方原话要点：VBR、无硬性码率上限、帧率与拍摄一致、H.264 High Profile、逐行、2 个连续 B 帧、闭合 GOP=帧率一半、CABAC、4:2:0、MP4 moov 前置（faststart）、无 edit list。

抠细节：
- 码率随像素超线性涨：1080p→4K 像素 4 倍，推荐码率约 5 倍。竖屏 1080×1920 与横屏 1920×1080 像素相同，码率同档。
- 60fps 只比 30fps 多 50% 码率不是翻倍——帧间相关性更高。所以高帧率素材别按帧率比例线性加码率。
- 「传 4K 拿更高码率配额」：平台按上传分辨率分档转码是通行经验，1080p 内容硬拉 4K 上传能换更高分发码率但缩放伪影与上传体积同步放大，AI 素材本身细节有限时收益存疑，要试就 A/B 同一条私密上传对比，别当定律。

### 2.2 国内平台口径（全部降级，谨慎引用）

- 抖音：官方未公开完整转码参数表。网传「1080p 竖屏导出 8–12 Mbps」为工程整合值；网传「码率超 6000kbps/文件超 72MB 强制压缩」「超 1080p 压回 1080p」与 8–12Mbps 建议自相矛盾，同文并存，不可当常量。臻彩视听/HDR10+ 1600nit 等说法出自 SEO 站，不采。
- B站：杜比视界投稿规格有杜比官方 FAQ：Profile 8.4、HEVC、10bit、HLG、最大 3840×2160 60fps、建议 30000kbps、mov/mp4/m4v，平台自动下转 SDR。普通投稿码率网传「1080p 高码率 ≥6000kbps、4K ≥20000kbps」；「AV1 直推/流量加权 15%」出自 SEO 站，不采。
- 可执行结论：国内平台统一按「1080p（竖 1080×1920）H.264 VBR 10–16 Mbps、4K 35–50 Mbps」导出，略高于 YouTube 官方档扛二压；最终以自己账号私密上传回看对比为准（验证方法见 §7）。

### 2.3 体积速算

体积 MB ≈ 总码率 Mbps × 时长秒 ÷ 8。例：1080p30 8Mbps+音频 0.192 → 60 秒约 61MB；4K30 45Mbps → 60 秒约 338MB。上传前先算，超平台文件上限/网速预算就降档，别传一半失败。

## 3. GOP / 关键帧间隔

- GOP=两个关键帧（IDR）之间的帧数。关键帧是完整画面，其余帧只存差异；间隔越短文件越大、seek/切片越细。
- 实测体量代价：-g 12 比 -g 60 大约 55%，全关键帧是 -g 12 的 3.4 倍；-g 60→30 文件 +16%，30→12 再 +33%。
- 三种场景三种设法：
- **上传平台**：闭合 GOP=帧率一半（30fps→15、24→12、60→30），YouTube 官方要求；国内平台无公开要求，照此设无害。
- **自建流媒体/HLS**：固定 2 秒 GOP（30fps→60），各档对齐、关场景切关键帧 `-sc_threshold 0`，分片必须以 IDR 开头。
- **本地归档/下载**：默认长 GOP（x264 默认 250）体积最小，但剪辑回套 seek 慢，中间片别用长 GOP。
- 场景切关键帧：默认开启对画质友好（切镜处强制 IDR 避免跨镜预测污染）；只有需要严格对齐分片/平台规格时才关。上传 YouTube 按官方关（`-sc_threshold 0`+固定间隔）。
- B 帧：2 个连续 B 帧为上传标准；本地归档可开更多换压缩率，代价是编码延迟与兼容性。

## 4. CRF vs 码率模式（率控制）

| 模式 | 逻辑 | 适用 | 坑 |
|---|---|---|---|
| CRF（恒定质量） | 质量恒定、码率随画面复杂度浮动 | 单文件归档、母版分发版 | 体积不可预测 |
| Capped CRF | CRF + `-maxrate` + `-bufsize` 封顶 | 流媒体分档、怕体积爆 | 封顶触发时复杂段画质掉 |
| VBR 两遍 | 先分析全片再分配码率到目标均值 | 体积有硬上限时 | 耗时翻倍，CRF 场景收益小 |
| CBR | 恒定码率 | 直播推流 | 点播浪费：简单段给多、复杂段饿死 |

CRF 数值抠点：
- x264 实用区 18–22（归档偏 18–19、日常 20–21、省体积 22–23）；x265 同画质约高 2–4 点（22–26 对应 x264 18–22）；SVT-AV1 起步约 30–35。**三家刻度不可互抄**。
- CRF 每降约 6，体积约翻倍；实测 CRF 18→32 体积差 3.6 倍、每 +3 点约省 20% 剩余体积。
- preset 是时间换压缩：slow/slower 同 CRF 体积更小但慢数倍；`ultrafast/veryfast` 同 CRF 体积明显更大。上传版用 medium/slow，赶时间 veryfast 必须同步降 CRF 补偿。
- `-tune zerolatency` 类低延迟调优会成倍放大体积，点播禁用。
- 决策：仰止默认 CRF 模式导出上传版（质量恒定、不用猜码率），只在平台/体积有硬限时切 capped CRF（maxrate=目标档 1.5 倍、bufsize=2×maxrate）。

## 5. 色彩细节

### 5.1 bt709 标记（SDR 默认）

- SDR 交付三标签全 bt709 + limited range（tv）：primaries=bt709、transfer=bt709、matrix=bt709。未标记文件 YouTube 按 bt709 猜，但其他播放器/平台猜法不一，必须写全。
- **本地实测坑**：源无标签时只加输出参数 `-color_primaries/-color_trc/-colorspace bt709`，ffprobe 显示 transfer/primaries 仍 unknown；必须在滤镜链加 `setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709` 才三项齐全。导出后必 ffprobe 回读，不看命令看文件。
- full range（pc）误标 limited 或反之：黑位抬灰或暗部死黑。AI 生成图/截图常为 full range，进时间线先确认 range 再转换，别只改标签不转数值。

### 5.2 10bit 与色带

- 8bit 每通道 256 级、10bit 1024 级。天空/雾/暗场渐变在 8bit+粗量化下出色带（banding）。
- 10bit 价值排序：HDR 交付必需＞调色中间片防色带＞SDR 上传（平台多转 8bit 4:2:0，收益主要在转码前保留渐变）。SDR 上传硬上 10bit H.264 兼容性差（High 10 Profile 多数设备不硬解），要 10bit 上传走 HEVC Main10。
- 防色带三招：调色全程高位深、导出前细颗粒抖动（见 §5.4）、暗部别压死留码值。

### 5.3 HDR10 / HLG

- YouTube HDR 官方要求：720p–2160p、10/12bit、Rec.2020 原色、Rec.2020 非恒定亮度矩阵、PQ 或 HLG 传递函数、元数据必须写进码流/容器；PQ 还应带 ST 2086 母版显示元数据+MaxCLL/MaxFALL，缺失时平台套 Sony BVM-X300 默认值；推荐编码 VP9 Profile2/AV1/HEVC，ProRes/DNxHR/10bit H.264 可但需极高码率；平台自动生成 SDR 版。
- PQ 是绝对亮度（上限 10000 nit）、HLG 是相对亮度。B站杜比走 HLG 底的 Profile 8.4。
- 红线：SDR 内容打 HDR 标签不会变 HDR，只会让平台按 HDR 误解码、颜色发灰发怪；没做 HDR 调色就老实交 SDR bt709。仰止默认 SDR，HDR 只在单独做 B站杜比/YouTube HDR 版时开（part18 已定）。

### 5.4 平台二次压缩应对：预锐化与颗粒（抠细节）

机制：颗粒/细纹理是高频低相关细节，运动补偿预测不了、变换后落在高频系数、量化时最先被清零；码率受限时颗粒越重、量化步长被逼得越粗，颗粒被抹成块状爬行伪影。AV1 的 film grain synthesis（编码端去颗粒传参数、解码端合成）使 Netflix 1080p+ 平均码率降约 36%，但创作者上传端用不上这招。

可执行应对（标注等级）：
1. **颗粒最后加、加细加轻**：调色/缩放全做完后在最终分辨率加细颗粒，粗大高对比颗粒吃码率且二压后变块。颗粒同时是防色带抖动，但强度要按平台码率档反推：码率档低就减颗粒，别硬扛。
2. **预锐化适度**：上传前轻微锐化可补偿转码软化；过锐产生白边振铃，二压后振铃被当细节保、更难看。参数宁小勿大，先私密上传 A/B 再定档。无统一数值，网传具体半径/强度，不引。
3. **给转码器留余量**：上传码率取平台档上限附近、分辨率不低于分发档、避免先压一遍再上传（代际损失 §0）。
4. **暗场与渐变单独检查**：二压最先崩的是暗部块、渐变色带、细字幕边缘；导出前抽这三类帧放大看。
5. 网传「加噪点防压/改参数骗过压缩/特定码率免二压」类玄学，无官方依据，不采。

## 6. 音频编码与响度

- 上传规格：AAC-LC、48kHz、单声道 128kbps/立体声 384kbps/5.1 512kbps。国内平台无公开规格，AAC 48kHz 立体声 192–320kbps 为通行值；192kbps 以上对人声/BGM 已接近透明，384 是给转码留余量不是听感必需。
- 采样率统一 48kHz（视频系），44.1kHz 素材导出时转 48k 防平台重采样劣化。
- 响度平台差异：
- Spotify 官方公布 -14 LUFS、真峰值 ≤-1dBTP（母带超 -14 时 ≤-2）。
- YouTube 不公布数值，实测约 -14 LUFS 且只压低不抬高——交太轻就一直轻。
- TikTok/Instagram 不公布固定值，网传 -14 为惯例非规格；Meta Reels 用 xHE-AAC 自适应响度管理。
- 网传「全平台统一 -16 LUFS 新规」出自 SEO 站，与 part18 结论一致不采；守 **-14 LUFS 集成、真峰值 ≤-1dBTP** 一版通吃。
- AAC 编码会抬真峰值（码间峰值），-1dBTP 余量就是防这个；压到 0dB 再编码必削波。
- 两遍 loudnorm 先测后调，比单遍动态处理更准且不动动态；能纯增益达标就纯增益，别无谓压缩动态。

## 7. 各平台上传实测口径与自测法

- 官方写死的只有 YouTube（编码表+HDR 表）与杜比 FAQ 的 B站杜比规格；抖音/快手/小红书/视频号/B站普通投稿的转码参数均未完整公开，网上数字多为 SEO 整合且互相矛盾。
- 「高播放保留高清晰、低热压得狠」类体验差异说法，无官方证实，不据此调参数。
- 自测法：同一母版出 3 档（官方档/1.5 倍/2 倍码率）私密上传 → 等转码完成 → 手机端+网页端回看暗场/渐变/字幕帧 → 选收益拐点档记进台账。每个平台测一次，参数以自测为准、网传为辅。
- 上传入口差异（网页端少一次转码、APP 勾高清）为网传经验，成本低可照做，但不当保证。

## 8. 母版与分发版参数表（画布导出预设）

| 预设 | 编码 | 关键参数 | 用途 |
|---|---|---|---|
| 母版归档 | ProRes 422 HQ（prores_ks profile 3）或 H.264 CRF16 preset slow | bt709 三标签、48kHz PCM/AAC 384k、faststart 不必需 | 归档、所有分发版源头 |
| 通用上传 1080p | H.264 High、CRF18–20、preset medium/slow | GOP=帧率/2 闭合、B帧2、yuv420p、bt709、AAC 192–384k 48kHz、faststart | 抖音/B站/YouTube 1080p |
| 通用上传 4K | H.264 High、CRF18–20 或 capped 45Mbps | 同上，GOP=帧率/2 | B站/YouTube 4K |
| 竖屏短视频 | H.264 High、1080×1920、CRF19–21 | 同上；响度 -14 LUFS/-1dBTP | 抖音/快手/小红书/视频号 |
| 自存省空间 | HEVC CRF24–26、-tag:v hvc1 | bt709、AAC 192k | 本地备份非分发 |
| HDR 单独版 | HEVC Main10、10bit、Rec.2020 PQ/HLG+元数据 | 码率按 §2.1 HDR 表/B站杜比 30Mbps | 仅明确 HDR 渠道 |

注：ProRes 1080p 约 220Mbps、4K 约 880Mbps，体积先算再导。画布实现：预设表写死、首屏只露「导出」一键选平台、参数进高级；导出后自动 ffprobe 回读校验（编码/profile/色彩三标签/响度）不过门报警。

## 9. 本地 ffmpeg 命令模板

```bash
# 通用上传 1080p30（CRF 模式，bt709 三标签写全，faststart）
ffmpeg -i master.mov \
-vf "format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709" \
-c:v libx264 -profile:v high -preset slow -crf 19 \
-bf 2 -g 15 -keyint_min 15 -sc_threshold 0 -flags +cgop \
-color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
-c:a aac -b:a 320k -ar 48000 -movflags +faststart upload-1080p.mp4

# capped CRF（体积封顶：maxrate 12M、bufsize 24M）
ffmpeg -i master.mov -c:v libx264 -preset slow -crf 19 -maxrate 12M -bufsize 24M \
-pix_fmt yuv420p -c:a aac -b:a 320k -ar 48000 -movflags +faststart upload-capped.mp4

# 母版归档 ProRes 422 HQ
ffmpeg -i timeline.mov -c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le \
-c:a pcm_s24le -ar 48000 master-prores.mov

# 自存 HEVC（苹果可播 tag）
ffmpeg -i master.mov -c:v libx265 -preset medium -crf 24 -tag:v hvc1 \
-pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 archive-hevc.mp4

# 只换容器不重编码（零代际损失）
ffmpeg -i in.mkv -c copy -movflags +faststart out.mp4

# 导出后回读校验（看文件不看命令）
ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,color_space,color_transfer,color_primaries,color_range -of default=nw=1 upload-1080p.mp4
```

模板说明：GOP 按帧率改（24→12、60→30）；setparams 是无标签源写全色彩标签的必需步（§5.1 本地实测）；响度先两遍 loudnorm 到 -14 LUFS/-1dBTP 再进导出链，或导出后单独处理音频轨 stream copy 视频。

## 10. 来源

- YouTube 官方推荐编码/HDR 规格（多源转引一致）：https://rushilo.com/blog/youtube-export-settings ；HDR 官方页：https://support.google.com/youtube/answer/7126552?hl=en-GB&ref_topic=9257439
- 编码效率基准：https://www.forasoft.com/learn/video-quality/articles-vqm/codec-comparison-real-content ；生产口径：https://blog.blazingcdn.com/en-us/av1-codec-for-streaming-bandwidth-savings-vs-encoding-cost ；单样本实测：https://sizeclip.com/guides/h264-vs-hevc-vs-av1-vs-vp9/
- GOP/CRF 实测：https://rendobar.com/blog/ffmpeg-encoding-settings/ ；流媒体分档：https://www.viddlp.com/best-encoding-settings-for-streaming/
- B站杜比官方 FAQ：https://professionalsupport.dolby.com/s/article/FAQ-%E6%9D%9C%E6%AF%94%E8%A7%86%E7%95%8CUGC%E8%A7%86%E9%A2%91%E5%88%B6%E4%BD%9C%E5%87%86%E5%88%86%E4%BA%AB%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98%E8%A7%A3%E7%AD%94?language=zh_CN
- 颗粒与二压机制：https://uncompressed.io/guides/film-grain-after-upload ；https://www.holygrain.com/blog/film-grain-and-video-compression/
- 代际损失：https://www.appear.net/learn/live-broadcast-transcoding/ ；https://webiano.digital/knowledge-base/video/video-quality/generation-loss/
- 响度口径：https://valmera.io/tools/audio-loudness-targets ；https://voicefinder.io/en/blog/what-is-lufs
- 降级不采的 SEO 口径示例（抖音/B站网传数字）：https://www.databrush.com/article/579.html ；https://www.lunxiao.com/article.html?id=5773
- 本地实测：ffmpeg 8.1.2 编码器清单、setparams 色彩标签回读（2026-12-14）。

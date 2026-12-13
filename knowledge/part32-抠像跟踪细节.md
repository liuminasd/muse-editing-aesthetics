# Part32 抠像与跟踪细节（往死里抠版）

> 2026-12-14 深挖。标注：=官方文档/多源一致/本机实查；=由原理或单源经验推得；=单源说法、SEO 站数值或查不到。
> part10 已有三种抠像分工、剪映基础参数、本地模型选型，本篇只补参数全表、翻车修补、跟踪、合成融合与工具速度，不重复基础。
> 本机实查（2026-12-14）：ffmpeg 8.1.2，4 核、内存 7.8GiB（可用约 0.9GiB，跑大模型前先关占用）；滤镜 chromakey/colorkey/despill/alphaextract/alphamerge/erosion/dilation/gblur/boxblur/blend/overlay/noise/vignette/curves/colorbalance/colortemperature/lut3d/tmix 齐全。
> 来源质量声明：中文检索本轮 SEO 农场密集（未来日期、参数表互抄），其数值一律降级只借结构；官方（Foundry/Adobe）与英文实测源优先。social.search 本轮中文结果基本被降级，仅 1 条英文 Photoshop 修边教程可用，已注明。

## 1. 绿幕抠像参数全表与顺序

### 1.1 铁顺序（多源一致）
**垃圾蒙版 → 拉键 → 修蒙版（Clip 黑/白、收缩、羽化）→ 去溢色 → 合成匹配**。理由：先定强度再压溢色，顺序反了改强度会把溢色重新带出来；键控器只管透明度，颜色清理交给专用 despill，别让一个滑杆干两件事。
- 垃圾蒙版先裁掉灯架、话筒杆、布边，键控器只评估人物附近像素。
- 判断一律看蒙版视图（白=保留、黑=透明、灰=半透明），目标：背景纯黑、主体纯白、仅发丝等细边留一圈灰。预览必须 100% 全分辨率，1/2、1/4 预览藏发丝细节，会对着糊图调参。

### 1.2 双键法（专业分工，单键的上限）
严肃合成拆两个蒙版：**硬核心键**（拉狠，锁躯干衣服全不透明，不看边缘）+ **软边缘键**（拉柔，只管发丝、运动模糊、半透明布料，中心噪点被核心键盖掉）。剪映只有一个键，等于被迫在「躯干透」和「发丝断」之间二选一——这是剪映抠像天花板，不是参数没调对。本地 ffmpeg 可用两条 chromakey 支路 + alphamerge 叠加近似双键。

### 1.3 参数全表

| 参数 | 作用 | 经验值/范围 | 标注 |
|---|---|---|---|
| 取色 Screen Color | 蒙版的统计基准，吸错后面全错 | 吸无褶皱无阴影的干净绿，远离边缘 | |
| 强度/容差 Intensity/Tolerance/Similarity | 离键色多远还算背景 | 剪映 80–100 先拉满再回调，停在「绿布刚消失」；推过头发睫毛手指缝一起没 | |
| Screen Gain（Keylight） | 键的狠度 | 默认 100，Adobe 建议 ≤110；宁可先调 Clip 黑/白，Gain 吃边缘最快 | |
| Screen Balance | 非键两通道权重 | 绿幕约 50%、蓝幕约 95%，不行试 5/50/95 三档 | |
| Clip Black | alpha≤此值→全透明，清背景灰雾 | 升到背景纯黑停；单源给 40%（过狠，硬边） | 原理，40% |
| Clip White | alpha≥此值→全不透明，补主体针孔 | 降到主体纯白停；单源给 90% | 原理，90% |
| Clip Rollback | Clip 拉过头后找回边缘细节 | Clip 后微加 | |
| 阴影 Shadow（剪映/Ultra Key） | 压暗部绿残留/保暗部主体实心 | 剪映 10–30，过头脖子手黑边；黑发黑衣变透时升 | /原理 |
| 平滑 Smooth | 消锯齿 | 剪映 30–50 | |
| 收缩 Choke / Screen Shrink | 蒙版向内吃 1–2px，去绿线 | 几格即可；AE Simple Choker 正值收缩，单源 -0.5~-1.5 是扩张包发丝（方向与多数工具相反，勿照抄符号） | 原理，数值 |
| 羽化 Feather/Soften | 边缘过渡带 | 剪映 5–15 不超 20；像素口径 0.3–0.8px（硬边）/1px 消阶梯；过头人物浮起、发光感 | / |
| 边缘距离（剪映） | 蒙版外扩范围 | 拉大吃绿边但咬人物，小心 | |
| 溢色抑制 Despill | 抽掉皮肤头发白衣上的绿反光 | 剪映中偏右、经验 20%–40%；拉满抽走本色、边缘发灰偏品红；Ultra Key 先 Desaturate 再 Range/Spill | /顺序 |
| Despot Black/White | 去孤立噪点斑 | 蒙版有雪花点时开 | |

口诀版顺序（SEO 源，仅作记忆）：先大锯齿（平滑）→ 再绿边（边缘距离/饱和）→ 最后毛边（羽化），与 1.1 铁顺序不冲突时可用。

### 1.4 拍摄端决定上限（后期只能救两成）
- 人离幕 ≥2m（英文源 6 英尺≈1.8m，中文源 0.5–1m 偏乐观，按 2m 执行）；幕布与人物分开打光，幕布亮度差控制在 2/3 档内；褶皱每道都是深绿带，逼你把容差拉宽。
- 头发肩膀后加轮廓背光，物理上淹没绿溢色，比后期压溢色有效。
- 锁曝光对焦、关美颜与自动 HDR、ISO 压低、快门 ≥1/50、最高码率/4:2:2 优先；4:2:0 色度压缩+机内锐化=阶梯边，关锐化。绿在传感器上有双倍采样点，绿幕细节优于蓝幕；金发/黄绿道具/绿衣是绿幕死穴。
- 衣服带绿：换衣服最省事，换不了改自定义抠像涂人，别跟色度键死磕。

## 2. 智能抠像翻车场景与修补

| 翻车 | 机理 | 修补 | 标注 |
|---|---|---|---|
| 头发断裂/成块 | 发丝细于 1px，同时沾发色与背景色；强度过头先断发梢 | 降强度+升平滑/边缘，100% 看发梢连续为准；逆光发丝与暗色树叶重叠处 AI 会误判，调整画笔补几笔（单源实测 5 分钟内） | / |
| 透明物（玻璃瓶/薄纱/水） | alpha 是连续值，智能抠像多输出二值实心轮廓；剪映把瓶子抠成实心，降图层不透明度连高光一起压假 | 达芬奇 Magic Mask 能给半透明层次（单源）；细气泡仍保不住要贴素材；拍摄端避开或实景合成（part10 已定） | |
| 快速运动/动态毛发 | 每帧形态剧变+运动模糊，蒙版漂移抽搐；单源边牧狂奔 3 秒漂移 5–6 次、修正约 20 分钟 | 加密关键帧逐段纠正；剪映时序连贯性反优于达芬奇（单源）；变速后别再生成蒙版，帧率变化让追踪混乱，先定最终速度再抠 | |
| 同色/近色背景 | 草地黄绿≈狗毛、绿衣≈绿幕，算法分不开 | 换背景/换衣；despill 分不清绿道具与绿反光，需道具 holdout 蒙版+肤色反向校正防品红 | |
| 夜景霓虹动态光 | 背景高频变化，边缘光色乱跳 | 单源未给完整结论；推断：降羽化、靠接触阴影与颗粒统一掩盖，别追像素级边缘 |
| 人物太小 | 占画面 <1/3 边缘锯齿（part10） | 放大构图或接受描边风格化 | |
| 边缘光晕 halo | 蒙版不匀留一圈亮边 | PS 涂抹工具强度 20% 推蒙版边（social 源 PiXimperfect 英文教程）；或最小值滤镜均匀收缩 1px、收缩选区 | |
| 导出色边 | alpha 预乘/直通不一致 | 导出选 Premultiplied 预乘；达芬奇加最小量去边=1 消紫绿杂边（单源） | |

通用修补纪律：闪烁跳边导出前满屏放一遍才看得见；蒙版时间平滑（相邻帧 alpha 混合）压时序闪烁（part10）。

## 3. 跟踪细节

### 3.1 三型选型（按几何选，不按软件选）
| 型 | 贴什么 | 给什么 | 解决不了 |
|---|---|---|---|
| 点跟踪 | 可辨认 2D 特征；1 点=位置，2+点=加旋转缩放 | 位置/防抖/小元素跟随 | 透视面、带视差的 3D 机位 |
| 区域/平面跟踪 Planar | 刚性平面：屏幕、招牌、墙、海报、车身 | 四角钉 corner pin，扛倾斜旋转透视 | 脸、布料、曲面、跨多深度像素 |
| 摄像机跟踪 3D | 机位真平移、有真实视差 | 相机路径+点云，元素坐进空间 | 纯摇镜/纯变焦无视差可解；需地面平面+一个真实尺寸才有尺度 |

达芬奇免费版有点+平面跟踪，摄像机跟踪与 AI IntelliTrack 需 Studio。平面跟踪选表面大、清晰、无运动模糊、畸变小的一帧起手，有镜头畸变先校正再分析。

### 3.2 点怎么选（漂移九成死在这）
- 选高对比、非重复、有纹理的角点（窗框、瓷砖边、螺丝、标签）；直边会沿自身滑动无锚点；平墙、镜面、反光玻璃、快速手、会被头发盖住的耳朵必漂。
- 平面至少 3 点、3D 至少 6 点分布不同深度；点多不如点能扛遮挡。移动杂物（过路车、挥手）先画蒙版让跟踪器忽略。
- 搜索区要够大扛快速位移；改全局参数会动到已跟好的帧，坏帧只手动修坏帧。

### 3.3 漂移修补与遮挡
- 丢锁主因：运动模糊、遮挡、低纹理、反光、镜头畸变。先看镜头几何/纹理/深度/反光再动设置。
- 坏几帧的四招：①offset 到附近全程可见的特征；②手动关键帧让软件插值；③分段跟踪再拼接；④平面跟踪+几个点跟踪叠加稳固。
- 遮挡段：切手动关键帧，遮挡前后各留一锚点；平面跟踪靠整面像素，局部被挡仍能扛（招牌被人走过）。
- 验收：看置信/误差曲线不只看叠加预览；3D 解算平均误差 <1px 合格、1–3px 可见漂移、>3px 删坏点重解；交付尺寸重投影误差 ≤1–2px、200% 看不滑；达芬奇 Steady 模式锁平面查残余漂移，比成品插入更暴露问题；棋盘格测试贴一遍。
- 台账记：镜头/焦段/软件版本/解算误差/手动键数/遮挡段，与 part18 工程规范同路。

## 4. 合成融合（抠得干净只是入场券）

失败多发生在融合不在蒙版：完美抠像贴亮窗前照样假。四统一顺序：**光位 → 光质软硬 → 色温 → 对比/颗粒景深**，方向错了后面全白搭。

1. **光方向**：主体受光面与背景光源同侧；反了直接换背景板或镜像背景，别修。中文源称方位差 30° 以上立刻违和，方向结论可信、角度数字不引。
2. **边缘光 light wrap**：背景亮色沿主体边缘渗一圈。做法：滤色/线性减淡层，吸管吸背景高光色（不凭空想白），柔边画笔沿受光边描，不透明度 30–50%、模糊 1–3px；英文源同理 screen/soft light 低不透明。光效层不透明度 30–60%。
3. **接触阴影+投影**：两层——脚底紧贴的深色小阴影（正片叠底、几像素宽、边缘锐）+ 顺光向拉长变软的投影；模糊 8–20px、不透明度 30–50%；阴影色别用纯黑，吸环境暗色（如森林 #2a3d2a）；接触处再扫一圈 15–25% 环境遮蔽暗角，几像素宽是落地感关键。水面/抛光地面加翻转倒影 10–20%+动感模糊。
4. **色温/黑位匹配**：先去色看黑白对齐明暗对比，再对色：阴影高光分别带背景色偏（黄昏=高光橙、阴影青）；匹配颜色工具只做第一步，会压塌影调。黑位抬到背景黑位地板，否则深发深衣像剪纸洞。中文源给色温拉 200–500K、曝光 ±0.3–0.7，只借方向。
5. **景深匹配**：背景模糊随距离渐变，用镜头模糊+深度蒙版不用均匀高斯；前景虚化元素夹在主体与背景之间卖空间。极浅景深让发丝布料难抠，拍摄收一档光圈给后期留活。
6. **颗粒统一最后做**：合成完在最上层盖统一颗粒，50% 灰+柔光+杂色 1.5–3% 单色高斯；英文源：给更干净那层补颗粒、合成后统一加。颗粒同时是批次色差粘合剂（part25）。
7. **氛围层**：雾/尘/雨按深度分层，远淡近浓；空气透视缺失是合成假的主因之一。
8. **三遍检查**：缩到 25% 看整体（一眼假=光位/透视）、去色看黑白（明暗）、100% 看边缘颗粒。

伪精确警告：某英文站称光向须准 ±1.2°、曝光 0.15EV、引 NIST 研究称 420ms 识别——查无实据，按营销话术降级。

## 5. AI 抠像工具现状（参数与速度）

| 工具 | 速度（CPU） | 内存/体积 | 边缘质量 | 许可 | 标注 |
|---|---|---|---|---|---|
| MediaPipe Selfie 二值 | M2 Max 9.5–11.3ms/帧；256×256 mask | 244KB 级 | 飞丝抹平、二值无半透明 | Apache-2.0 | |
| MediaPipe Multiclass 六类 | CPU 134–161ms/帧（M2 Max）；ONNX 版笔记本约 35ms；GPU 23.5ms | 16MB 级 | 分头发/皮肤/衣服，可「保脸放发」；256 分辨率不解析单根发丝 | Apache-2.0 | |
| rembg u2net | 0.12s/图（6 vCPU 中位，499 图） | 176MB，峰值 2.1GB | 典型图与 ISNet 打平，头发弱 | Apache-2.0 | |
| rembg u2net_human_seg | 353ms/帧（M2 Max） | — | 专攻人形 | MIT（代码） | |
| rembg isnet-general-use | 0.33s/图；+ViTMatte 边缘模式约 1.7s/图，误差比 u2net 低 21% | 179MB，峰值 2.8GB | 可跑模型里最干净 | Apache-2.0 | |
| BiRefNet lite/general | rembg 旧 ONNX 导出：6 核机直接 OOM 被杀；重导出后 4 vCPU lite 6.5s/图、general 24s/图；笔记本 4 线程 lite 8.8–9s、general 28.5–29.4s | 224MB/973MB；旧导出峰值 >6.6GB，重导出 1.6/4.4GiB | 头发最好（part10：94% vs u2net 71%） | MIT | |
| BRIA RMBG-2.0（rembg 默认） | 12GB 机跑不完一张被杀 | 1024MB，峰值 >6.9GB | — | **CC BY-NC 非商用** | |

- 红线重申：rembg 2.0.80 起默认 bria-rmbg 非商用且吃内存，必须显式 `-m u2net` 或 `isnet-general-use`。本机 7.8GiB 内存，BiRefNet 旧导出必爆；即便重导出 6.5–24s/帧，视频逐帧不可行，只配单帧/封面。
- 边缘模式：`-vm` ViTMatte 值得开（人像误差 13.97%→9.07%，part10）；`-ppm` 后处理蒙版毁软边，软边素材禁用。
- 组合拳：MediaPipe multiclass 概率图 × BiRefNet 高清蒙版，补背景假阳性+找回飞丝边；本机版降级为 multiclass × isnet。
- 时序：逐帧独立分割必闪，mask 时间平滑/光流传播是视频抠像与图片抠像的分水岭；剪映胜在时序连贯不在单帧精度。

## 6. 本地等价与画布建议

### 6.1 本地 ffmpeg 链（滤镜本机实查齐全，参数逐素材调）
- 绿幕：`chromakey=color=0x00FF00:similarity=0.1:blend=0.1`（similarity≈强度、blend≈羽化）→ alpha 通道 `erosion` 收缩 1px 级 → `gblur` 轻羽化 → `despill=type=green:mix=0.5:expand=0`（mix 默认 0.5，expand 控溢色图扩张；green 默认 -1）→ overlay 合成。顺序照 1.1：先键、再修蒙版、后 despill。
- 双键近似：两支路 similarity 一高一低，核心支路 alphamerge 盖边缘支路中心。
- 边缘光：alphaextract 取蒙版→dilation 扩边→与原蒙版差集得边缘带→填背景高光色→screen 混合低不透明。
- 接触阴影：蒙版纯黑→纵压 0.3→gblur→alpha 0.4 垫底（part10 已有）；投影再加倾斜偏移顺光向。
- 颗粒统一：合成后 `noise=alls=8~15:allf=t+u` 级别全片一层（part25 口径 8–15%）。
- 跟踪：本地无平面/摄像机跟踪；OpenCV CSRT 点跟踪约 20ms/帧（part10），需装 opencv-contrib+画布框选 UI；平面四角钉可用 perspective 变换+手动关键帧冒充，自动解算不做。

### 6.2 画布「高级」增补（不动首屏）
1. 抠像面板按铁顺序排：取色→强度→收缩→羽化→溢色，蒙版视图开关置顶，参数带经验区间提示与过头警告（发梢断/黑边/发灰）。
2. 双键模式开关（核心/边缘两组滑杆），标注「剪映没有、本地任务桥跑」。
3. 融合四统一检查单：光方向（选背景光向箭头）、边缘光色吸管+强度、接触阴影开关+方向、色温滑杆、颗粒统一开关，逐项打勾才许导出。
4. 跟踪：点跟踪框选 UI+遮挡段手动键标记；平面/3D 明说去达芬奇，不假装。
5. AI 抠像档位：预览 MediaPipe、成片 isnet+ViTMatte 任务桥、封面单帧可 BiRefNet；默认模型锁 u2net/isnet 防非商用误触，界面明示许可。

## 来源
- Foundry Keylight 官方参考：https://learn.foundry.com/nuke/11.1/content/reference_guide/keyer_nodes/keylight.html
- Adobe Keylight 教程：https://www.adobe.com/uk/learn/after-effects/web/create-video-visual-effects
- Keylight 手册 PDF：https://untamedscience.com/wp-content/uploads/2016/08/Keylight_1.2_AE.pdf
- 绿幕五步管线：https://mrscandrett.github.io/lessons/technical-elements/camera/green-screen-chroma-key.html
- 双键/去溢色：https://seemerce.com/en/learn/motion-video/motion-and-vfx/vfx/green-screen/
- Ultra Key 参数：https://removebg.ltd/blog/remove-green-screen-in-premiere-pro/
- 跟踪三型（达芬奇）：https://davinciresolveclub.com/fusion-tracking-davinci-resolve/
- 跟踪丢锁修补：https://www.skillveris.com/blog/motion-tracking-for-ai-composited-shots
- 跟踪选点：https://seemerce.com/en/learn/motion-video/motion-and-vfx/vfx/tracking/
- 合成融合流程：https://domer.io/blog/ai-background-replacement-and-filters-workflow
- 光影四查：https://seemerce.com/en/learn/graphic-design/design-tools/photoshop/compositing/
- rembg 实测：https://www.creativeainews.com/articles/rembg-background-removal-models-tested-2026/
- BiRefNet CPU 实测：https://www.cutoutlabs.com/blog/birefnet-cpu-inference-without-losing-quality
- 分割速度表：https://mer.vin/2026/09/which-ai-video-models-actually-take-a-first-and-last-frame/
- 中文 SEO 源（数值已降级）：https://www.runmie.com/51116.html ；https://www.cdtcy.cn/news/dsplmsckxzsbyflkbgjzmbsjmfkxgjczbzjslmbxzhdgjqycjqc.html ；https://www.lunxiao.com/article.html?id=17972 ；https://www.jxcc8.cn/cosplayhouqi/gufeng-cosplay-houqi-beijing-hecheng.html
- social 源：Instagram PiXimperfect 修 halo 教程（涂抹 20%），英文，https://www.instagram.com/reel/DKpJH3XS8Zd/

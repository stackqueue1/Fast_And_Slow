# 《听雨渠·王维遗境》首轮 Demo 试装

**FS-010 · 2026-11-10 · 已实现并通过自动化验证，待人工试玩**

在 `75dcdd9` 的可玩关卡上接入 [素材包](../../assets/game-ready/README.md)。以 [无限画布素材提示词](素材生成/第1轮/听雨渠·王维遗境_素材提示词.md) 的画面层级与素材锚点为准，沿用现有解谜、移动、碰撞、战斗和存档。Godot 4.7.2，Windows x64。

| 任务 | 负责 | 文件范围与验收 |
| --- | --- | --- |
| FS-010.1 场景与机关 | level | `game/forest.gd` 及场景绘制，贴图与水渠状态、可踩边、运动平台对齐。 |
| FS-010.2 主角 | player | `game/player.gd` 及主角图集，动作匹配输入，脚底和斩击时点可辨。 |
| FS-010.3 敌人与特效 | combat | `game/enemy.gd`、`game/encounter.gd` 及对应图集，三种敌人的预警、攻击、恢复可辨。 |
| FS-010.4 UI 与验收 | 指挥中心 | `game/main.tscn`、`game/session.gd`、UI 资源及导出。检查实机画面、键盘短线、模拟手柄稳线、存档、敌人接触与构建启动。 |
| FS-010.5 拨草 | player | `game/interactive_grass.gd` 及三组草图集。七簇草按角色通过方向播放一次，局部 9 项检查通过。 |

各模块使用从 `assets/game-ready` 复制的 91 张运行贴图。构建独立存放在 `build/tingyuqu-demo`，本版存档与旧构建分开。工作区已有的文档重排未纳入此次改动。

## 验证记录

- Godot 4.7.2 导入通过。Windows x64 构建在本机启动并通过 OpenGL 渲染检查。
- 以构建内嵌资源运行四套回归。键盘短线 3028 帧、模拟手柄稳线 3313 帧，均走通至终点并继续存档。关卡冒烟 36 项、敌人接触 22 项，均零失败。
- 复核标题、洞窟、水渠排水与蓄水状态、溢流、树冠、围场和终点画面。主角使用细轮廓，渠水、可踩边和围场预警采用不同亮度。
- 本机未检测到实体手柄。下一步人工盲玩，记录解谜卡点、可踩边辨识、战斗预警和首次通关时长。

发布状态为本地试玩，暂无待审批事项。

## FS-011 · 手感与探索版 · 2026-11-11

根据首轮试玩反馈调整现有 Godot 关卡。角色起步、制动和空中转向加快，上升高度约 96 世界像素，着地提前 3 个物理帧。反向输入从 7 帧缩至 3 帧。斩击提早出手，刀光贴合可命中的距离，击中时有轻微镜头反馈。

探索可视宽度从 960 降至 600 世界像素，人物画面尺寸放大 60%。镜头给前进方向留出余量，封闭战斗时拉开以容纳两侧预警。远山与远松按不同速度横移，地形标记跟随关卡坐标。围场之后加了低岩檐、低处林径和两级石阶，存档点后移 600 世界像素。

参考 Team Cherry 对攻击距离的迭代和《苍绿之径》的背景与前景处理。 [手感迭代](https://www.teamcherry.com.au/blog/2017-begins-with-a-switch) · [场景前后对照](https://www.teamcherry.com.au/blog/hollow-knight-then-and-now)

本地构建位于 `build/tingyuqu-feel/FastAndSlow.exe`。Windows 启动与渲染通过。键盘短线、模拟手柄稳线、41 项冒烟及 22 项敌人专项检查均通过。下一步由首次玩家确认手感、镜头和探索节奏，实体手柄仍待实测。

## FS-012 · 小怪巡逻与画面倍率 · 2026-11-11

复现旧版中玩家从 x=1695 走到 x=1685 后同一只小怪被删除。巡逻小怪现在随关卡生成，离开原触发边界后继续活动。各怪在侦测距离内且视线畅通时进入接近状态，达到出招范围后面向玩家预警。释放前复核距离、正面和视线，预警锁定的方向继续用于该次攻击。

相对 FS-011，场景画面放大 1.5 倍，探索可视宽度为 400 世界像素。主角在屏幕上放大 2 倍，脚底锚点和原有碰撞尺寸维持原值。围场镜头沿玩家横向跟随，兼顾场地边缘。

本地构建位于 `build/tingyuqu-patrol/FastAndSlow.exe`。验证覆盖旧触发边界、小怪巡逻、接近、预警和绕背时取消释放。键盘短线、模拟手柄稳线、43 项关卡检查和 26 项敌人检查均通过。实体手柄仍待实测。

## FS-013 · 林景与交互提示

平地跑速从 230 调到 212 世界像素每秒。前景地面和草随关卡移动，中景目标滚动系数为 0.56，远景为 0.22。林径和有草的渠岸连续铺设矮草，部分草簇在玩家经过时弯动。

移除关卡内直接绘制的文字。交互距离内显示操作提示，诗句、路标和水渠线索通过阅读现场石碑查看。地形、关卡道具和 HUD 仍用各自的绘制层。

本地构建位于 `build/tingyuqu-forest/FastAndSlow.exe`。实机检查了两处相邻林径视角及石碑提示。键盘短线、模拟手柄稳线、47 项关卡检查和 26 项敌人检查均通过。实体手柄仍待实测。

## FS-014 · 普攻、动作帧与中景树

| 任务 | 负责 | 验收内容 |
| --- | --- | --- |
| FS-014.1 普攻与命中 | combat | 两段斩击在实际命中帧与判定区域对齐，命中时有顿帧、震屏、闪白、击退及粒子，敌人受击后仍可完成围场。 |
| FS-014.2 中景树 | level | 松树冠、树干和根脚完整，镜头移动时没有悬在半空的直线切口。 |
| FS-014.3 主角动作 | player | 主角跑步有完整步态，两段攻击有蓄势、挥击和回收，受击有独立姿势。以现有主角设定作为素材参考。 |
| FS-014.4 集成 | 指挥中心 | 通过关卡与战斗回归，检查 OpenGL 画面并导出 Windows 构建。 |

主角动作使用 [新版图集](../../game/assets/art/characters/hero_v2_atlas.png)。新增 32 个姿势，跑步、横切、上挑各八帧，落地、受击、退场各两帧，起步与急停各一帧。攻击的第五帧同时触发命中判定和主要刀光。两段前摇设为 0.068 秒，致命受击保留约 0.27 秒的退场动画后复活。

本轮用内置 ImageGen 生成素材。主角提示沿用短发、深青雨衣和棕色斜挎包，分别要求左右脚交替的完整步态、横切和上挑的命中姿势、过渡帧，以及落地和受击反应。松树提示要求透明底的雨后侧视墨色松树，保留完整树冠、弯曲树干和外露根脚。刀光提示要求透明底象牙金色近身弧光，第一段窄横切，第二段从近身低位扫向高处。

运行素材位置见 [第一段刀光](../../game/assets/art/effects/normal_slash_1.png)、[第二段刀光](../../game/assets/art/effects/normal_slash_2.png)、[宽冠成年松](../../game/assets/art/backgrounds/bg_mid_pine_mature.png)和[幼松](../../game/assets/art/backgrounds/bg_mid_pine_young.png)。

第一段范围为 54×30，第二段为 68×62 世界像素。运行时用同一矩形绘制刀光和计算敌人碰撞，地形仍会挡刀。击中后局部顿帧约 45 毫秒，震屏约 0.12 秒，受击目标闪白、后推，接触处散出火花。复验第二段时把刀光上端对齐抬起的刀尖，并补测上方命中边界。

本地构建位于 `build/tingyuqu-impact/FastAndSlow.exe`。原型冒烟 50 项和敌人专项 42 项零失败，键盘和模拟手柄均完成通关与存档回归。OpenGL 检查了两段命中、跑步姿势与中景树脚。实体手柄仍待实测。

## FS-015 · 走跑切换、长枪与五波围场

W 互动，↑ 向上攀爬，S 或 ↓ 向下。单次按住 A 或 D 以 212 世界像素每秒走路，短按松开后在 0.28 秒内同向按住则以 318 跑步。跑步使用上一版八帧跑姿，手柄可同向短拨、回中、再拨住。

长枪以出第一招时的状态选择连段。站立或行走时依次高扫、低扫、下砸，跑步时依次平刺、长突刺。蓝青枪痕带紫尾，贴图和命中矩形使用同一组范围。新图集共 42 帧，走路六帧、待机两帧、受击四帧、五招各六帧。第 4 个动作姿势对齐对应枪招的命中。内置 ImageGen 的动作提示采用同一青雨衣大学生，按图示拆分高低扫、落枪和奔跑突刺，保持脚底锚点，枪尖留出透明裁切边距。 [长枪动作图集](../../game/assets/art/characters/hero_spear_atlas.png)

受击后立即中断攻击和跑步，前 0.30 秒禁止控制，完整 0.70 秒保持闪烁免伤。围场五波各三只，上一只击败后先预警，再生成下一只。三种围场小怪画面和碰撞都放到原来的 1.3 倍，滴漏螺从围场地面登场。

实现完成，Windows 本地构建位于 `build/tingyuqu-spear/FastAndSlow.exe`。验证通过，构建实际启动并用 OpenGL 检查了五招命中画面。输入和受击检查 30 项、关卡冒烟检查 73 项、敌人专项检查 46 项全部通过。键盘与模拟手柄均从标题进入，完成解谜、攀爬回访、15 只围场小怪和终点存档。实体手柄和首次盲玩待实测。

## FS-016 · 巡逻怪体型、攀爬与普攻对齐

指挥中心完成本轮修订。围场内外的三种小怪统一使用 1.3 倍的画面与碰撞体。取得钩爪后，贴近粗纹墙按住空格或手柄 A 上爬。上爬速度从 170 降为 85 世界像素每秒，攀爬动作从每秒 8 帧降为 4 帧。需要换墙时，继续按住跳跃键并朝墙外推方向。

走路的高扫、低扫和下砸使用各自命中帧的枪尖作为枪痕终点。绘制和命中使用同一条扫掠轮廓，左右翻转共用相同数据。枪痕在命中姿势结束时消退。命中火花出现在枪痕与怪物碰撞体重合处。

实现完成，Windows 构建位于 `build/tingyuqu-spear-aligned/FastAndSlow.exe`。验证通过，170 项专项检查零失败，键盘与模拟手柄均完成两处换墙、15 只围场清场和终点存档。用 Windows 构建复核了左右朝向的三段枪招和攀爬画面。实体手柄仍待实测。

## FS-017 · 围场固定机位与三波出怪

指挥中心完成本轮调整。松开后 0.45 秒内同向再按住可进入跑步，第一次可长按。贴墙攀爬由 85 调为 127.5 世界像素每秒，动作帧率由 4 调为 6。

围场内宽由 656 收至 454 世界像素，两道闸门贴在固定机位的画面左右边缘。跳台向上移 14 世界像素。清场后开闸并恢复探索跟随镜头。

三波各 3、5、7 只。同波相邻登场通常间隔约 1.2 秒，各自有预警。每波三只催刻甲复用地面出生点，分别在石碑左侧、右侧和右侧靠远端。第二波一只滴漏螺在台上、一只剪叶蛾在上空。第三波两只螺分守跳台两侧，两只蛾从左右上空登场。围场催刻甲在冲锋前保持更远的距离，避免同波追近时挤到玩家身上。

实现完成，Windows 构建位于 `build/tingyuqu-arena/FastAndSlow.exe`。验证通过，188 项专项检查零失败，键盘和模拟手柄均以正常输入完成三波清场、开闸和终点存档。OpenGL 实机复核了固定构图和第三波 7 只同时在场。实体手柄和首次盲玩待实测。

## FS-018 · 湖岸碑文与攀爬

指挥中心完成本轮调整。原水渠机关、水轮、浮筏与湖中垫脚块移出场景，湖宽由 230 扩为 340 世界像素，湖面低于两岸 12 世界像素。未解谜入水扣一滴生命并返回入水岸，最后一滴生命耗尽时走正常复活流程。复原碑文后，月亮、光束与水色约两秒内渐变，玩家可沿缓坡涉水到对岸。

按 W 或手柄 X 打开石碑。两行提供指定换字选项，正解为「明」和「清」。对岸碑的第一人称短文是基于诗中山雨、秋暮和松泉景象的游戏内拟写。旧存档的解谜完成标记沿用为湖已净化。 [王维《山居秋暝》](https://zh.wikisource.org/zh-hans/%E5%B1%B1%E5%B1%85%E7%A7%8B%E6%9A%9D)

取得钩爪后，实体墙面与闸门均可攀爬，墙面标记已移除。到达墙顶后结束攀爬并登上边缘。侧跳需松开跳跃键再按，并同时朝墙外推方向。围场闸门上方的碰撞边界在清场后解除，攀爬和侧跳不会提前打开出口。

实现完成，Windows 构建位于 `build/tingyuqu-lake/FastAndSlow.exe`。验证通过，202 项专项检查零失败，键盘和模拟手柄均完成碑文、涉水、对岸读碑、换墙、围场清场和终点存档。鼠标选字和湖水渐变已在 Windows 构建渲染中复核。实体手柄和首次盲玩待实测。

## FS-019 · 水面游泳与淡月

指挥中心完成本轮调整。主角解谜后可在清水湖中游泳，移动时播放六帧划水，停下时播放两帧踩水，移动速度为每秒 150 世界像素，游泳时收起武器。角色贴图以世界水面坐标裁切，水线以下的角色像素不显示。淡月沿用亮月的原贴图与暖色，从 42% 不透明度随解谜过渡到 100%。

使用内置 ImageGen，以 `assets/源素材/王维遗境原型/UI及角色素材/CH_HERO_BASE.jpeg` 为主角外观参考。最终 [游泳图集](../../game/assets/art/characters/hero_swim_atlas.png) 保留透明底，按头部位置对齐后无损打包为 2304 × 832 像素。

```text
Create one production-quality game sprite sheet for a 2D side-scrolling swimming animation, using the attached CH_HERO_BASE as the exact character identity and drawing style reference. Preserve the young Chinese college student's black fringe, profile, warm skin, muted deep teal hood-down raincoat with a brown diagonal satchel strap, flat hand-drawn shapes, fine textured shading and clear silhouette. Every frame faces RIGHT in strict side view. Transparent alpha background, completely isolated characters. Layout a precise 4-column by 2-row grid of eight separate poses, with generous clear gutters. Wide 2:1 image. No writing, grid lines, VFX, shadows, water, scenery, visible reference pose, other objects or detached particles. Draw each pose from the head through the upper waist, enough body below the shoulders for the engine to cut it at the waterline, no legs needed. For poses 1–6, the head remains above an imaginary horizontal surface through the upper chest; keep the size and height of the head consistent, face pointing right. His body is prone and shoulders tipped forward just slightly, performing a surface breaststroke, with the arms and hands rising visibly higher than that imaginary waterline. Left-to-right and top-to-bottom: 1 arms bent together beneath chin, 2 fingertips reaching forward, 3 arms fully reaching right, 4 near arm sweeping outward with bent elbow, 5 near elbow pulls back and lifts, 6 hands recover towards the chin. Last two tiles (bottom row columns 3 and 4) are gentle treading-water idle frames, head upright, elbow softly bent under shoulders, one small adjustment in head and shoulder angle. Same head size, facial identity and brush finish in all tiles. Keep strong, crisp details on the face, sleeve seams, fingers and hair; clean antialiased alpha edges suitable for a high-DPI game asset. Make all eight tiles distinct and independently separable. Favor frame-to-frame consistency over dramatic gestures.
```

实现完成，本地构建位于 `build/tingyuqu-swim/FastAndSlow.exe`，实机动画位于 `build/tingyuqu-swim/preview/swim.gif`。验证通过，207 项专项检查零失败，键盘和模拟手柄完成游泳过湖、清场和终点存档。OpenGL 逐像素验证两个方向的水线以下均有 0 个角色像素。实体手柄待实测。

## FS-020 · 围场镜头与跳台

指挥中心完成本轮调整。进场与清场前后使用同一 2.4 倍镜头。入场时从当前可见中心开始，约 0.55 秒先慢后快地平移到两道闸门中央，缓停后锁定。两闸门内侧间距从 454 收至 352 世界像素，使两门与战斗范围能在原倍率下同时入镜。出怪位置按新闸门重排，三波仍为 3、5、7 只。 [Team Cherry 围场战斗实机参考](https://www.teamcherry.com.au/blog/watch-ari-die-repeatedly-in-this-new-hollow-knight-gameplay-video)

移除围场石碑的画面与碰撞。跳台顶面从离地 86 调至 94 世界像素，实测正常长按起跳高约 96 世界像素，从侧边可直接登台。Windows 构建位于 `build/tingyuqu-arena-focus/FastAndSlow.exe`，过场录屏位于 `build/tingyuqu-arena-focus/preview/focus.gif`。

实现完成，验证通过。Windows 构建 213 项专项检查零失败，键盘和模拟手柄都完成三波清场与终点存档。OpenGL 实机确认过场全程倍率恒定，普通跳跃的最高点比跳台顶面高约 2 世界像素。实体手柄待实测。

## FS-017 · 角色轮廓与贴图清晰度

指挥中心完成 FS-009.1 的画面返修。主角和三种小怪的 93 张分帧从原 JPEG 全尺寸拼版重新提取，清理透明边并收紧墨线。运行工程另从透明原件重出主角的 74 张动作帧。六套运行图集均使用两倍贴图尺寸，按原显示尺寸和脚底锚点接入。 [角色素材与锚点](../../assets/game-ready/characters/README.md) · [同尺寸前后对比](../../build/tingyuqu-character-clarity/character-comparison.png)

实现完成。Godot 导入通过，逐帧核对 93 张独立 PNG 和图集区域。验证通过，关卡冒烟 75 项、接触战斗 55 项、键盘和模拟手柄输入各 20 项均零失败，两条完整路线均走通。Windows 构建已在本机启动，内嵌资源的 75 项冒烟检查全部通过。 [本地试玩构建](../../build/tingyuqu-character-clarity/FastAndSlow.exe)

当前可本地试玩。实体手柄仍待实测，暂无待审批事项。

## FS-021 · 角色尺寸、攀爬、石碑和围场

负责对话为指挥中心。以站立帧的头身比例校准游泳、走路、跑步和跳跃，水线仍按湖面裁切。新攀爬姿势为抓墙、蹬起、收腿和重新挂住，每 0.25 秒完成一次向上蹬升。湖边石碑使用右到左的两列竖文，首字通过独立滚筒更换，界面底部仅显示操作键。移除敌方攻击路线标线，保留动作预警。围场镜头入场平移约 0.37 秒，全程保持探索倍率。

实现完成，验证通过。Windows 可执行文件已原生启动，内嵌资源通过 203 项专项检查。键盘与模拟手柄均完成滚字、过湖、取钩爪、三波清场和终点存档。实际渲染检查两个游泳朝向，水线以下角色像素均为 0。实体手柄与首次盲玩待实测。当前为本地试玩构建，公开发布需另行审批。 [Windows 试玩](../../build/tingyuqu-motion/FastAndSlow.exe) · [角色尺寸对照](../../build/tingyuqu-motion/preview/poses.png) · [攀爬预览](../../build/tingyuqu-motion/preview/climb.gif)

### 攀爬素材

[运行图集](../../game/assets/art/characters/hero_climb_hop_atlas.png)以主角 base 图和现有手持钩爪为参考。生成提示词如下。

```text
Create a polished transparent game animation sprite sheet from these references. Image 1 is the exact protagonist model and art style. Image 2 is the same small bronze handheld climbing hook he carries. Keep the young Chinese college student recognizable with his black fringe, deep teal hood-down raincoat, brown diagonal satchel, cropped dark pants, and brown shoes. Strict RIGHT-facing side profile in all four frames, full body and tool visible. Hand-drawn muted ink-wash textures, sharp clean silhouette. Pose sequence in an evenly spaced 2 by 2 grid, in reading order: (1) wall grip and crouch, hook held against an imaginary wall on the right, head close to it, both knees drawn up and one shoe planted against it; (2) upward launch, one arm reaches the hook almost straight up and right, rear leg extends downward as the planted foot pushes off; (3) airborne tuck, coat and satchel trail down, knees bend below the body while he carries the hook up toward the next hold; (4) catches the next hold with the hook, raised hook arm, slightly bent legs and one shoe returns toward the imaginary wall. Keep the wall-side front hand and front knee on the right, with visually distinct vertical changes in arm and leg angles across the four frames. Same head size, costume, silhouette scale and side viewpoint, all cutouts separate and fully inside their cells. The hook is a compact handheld item, never a long weapon. Genuine transparent background. No wall, scenery, labels, grid lines, text, effects, shadow, or duplicate figures. Each tile needs generous empty gutters and high native detail.
```

## FS-022 · 下一版前的代码重构

负责对话为指挥中心。Godot 主工程拆分角色动作绘制、连招计时、命中判定、弹道、沉降踏板、HUD 和存档进度。三类敌人的感知、速度、攻击距离、起手和素材锚点由 Godot 资源配置。地图集中提供场地布局、遭遇阵容和互动条件。百局象棋子工程将存档与设置读写、AI 搜索线程生命周期移出界面控制器。各模块的扩展入口见 [Godot 工程说明](../../game/README.md#扩展入口)。

实现完成。验证通过。Godot Windows 构建完成 221 项专项检查和音频切换测试，键盘与模拟手柄从开局到终点存档分别为 3,574 和 3,831 帧，与重构前一致。验证了旧版 v1 存档、未识别字段保留和存档快照隔离。象棋通过 3,382 项规则与谱例检查和 19 项界面检查。Godot 编辑器在受限环境报告过一次安全保存警告，导出的可执行文件已原生启动并完成包内回归。实体手柄待实测。当前交付本地构建，公开发布待审批。 [Windows 构建](../../build/tingyuqu-refactor/FastAndSlow.exe)

## FS-023 · 站立画面与石碑列顺序

指挥中心完成。陆地静止时固定站立帧。解谜石碑左列为月句、右列为泉句，首字滚筒与方向键同步对齐。对岸故事中的整首诗按原文排版。验证通过，122 项冒烟检查和键盘、模拟手柄通关均零失败，Windows 构建通过包内冒烟检查。 [本地试玩](../../build/tingyuqu-fs023/FastAndSlow.exe)

## FS-024 · 听雨渠全图导出

指挥中心完成。用当前 Godot 关卡以 2.4 倍同尺度渲染八块画面并拼接，范围覆盖林冠、湖面与水底、洞窟出生点、钩爪回访高墙、围场与林径终点。按湖水净化、近路和围场开放的状态输出静态场景。核对接缝重叠区域，抽样最大差异为单通道 1/255。 [高清全图](../../build/tingyuqu-map/tingyuqu-full-map.png) · [缩略预览](../../build/tingyuqu-map/tingyuqu-map-preview.png)

## FS-025 · 素材分类与 FS-023 路径盘点

指挥中心完成。按场景与光雾、地形与植被、人物与敌人、动效与界面、音乐与音效分类。原有提示词后补原稿、分件、重绘和游戏资源路径，后续新增素材放在第 15 节。以 FS-023 可执行文件为准核对 164 个美术和音频文件，其中 131 个可由主场景追踪、33 个为包内保留素材。另核对工作包、原稿和验收图，合计 721 个素材文件。文件链接已逐条校验。 [素材提示词](素材生成/第1轮/听雨渠·王维遗境_素材提示词.md)

## FS-026 · 七窟一环素材后处理与目录

指挥中心负责目录、README、00–06 组及验收。FS-026.1B 由 props 负责 07–12 组，FS-026.2 由 effects 负责 13–14 组，FS-026.3 由 actors 负责 15–16 组。按房间、机关、角色、界面及参考图交付 672 张，清理确认的底色和杂边，逐帧写明锚点与播放限制。目录逐条补充原型及新增素材的中文用途。 [素材目录](../../assets/game-ready/catalog.csv) · [用法与限制](../../assets/game-ready/README.md)

实现完成，验证通过。1,138 个目录项与文件一一对应，原 422 张 PNG 的尺寸和透明度数值与旧表一致，全部 1,094 张图通过 Godot 解码，44 个已有 Godot 资源的引用可达。下一步按新关卡的显示尺寸选图和试装。暂无待审批事项。

## FS-027 · 七窟一环试玩版

指挥中心负责流程、战斗、存档、集成验收与 Windows 构建。FS-027A 负责连续七区地形与竖井，FS-027B 负责净湖、石叶、水轮配流和回访机关，FS-027C 负责七区美术试装和运行预览。新主场景由七区坐标、机关和美术分开维护，沿用现有角色手感、长枪和三波围场；场外布置五类敌人。三处存档独立于原型文件，旧档迁移到安全复活点。 [地图设计](map/听雨渠七区重构/地图说明.md) · [运行与源码](../../game/README.md)

实现完成。最终 Windows 包内 41 项整合检查零失败；实按键分段通过无爪上 B 井、配流检修廊、取爪、F / D 回程、G 攀爬、H 竖井及 I 至 OUT。RA / RB 分别通过连续跑酷检查，两处奖励只结算一次，合计 240 文。新围场用模拟键盘、模拟手柄均清完 15 只敌人。Windows 可执行文件原生启动测试通过。下一步盲玩确认路线提示、解谜难度、回访手感，并在实体手柄上试跑。 [Windows 构建](../../build/tingyuqu-fs027/FastAndSlow.exe) · [待验收项](../../game/KNOWN_ISSUES.md)

## FS-028 · 主线跳台与回程空间

指挥中心修复回声栖洞的低顶卡点，将初始地面接通至暗湖，把暗板抬到可选暗龛。暗湖西岸、苔窟与取爪线增加较宽的可穿底石台。水轮分水板挪到顺着检修台阶下行的位置，检修线可沿原路返回。水穷石窟的浅滩台阶接回上层石桥。主线进度门、存档格式和角色跳跃参数沿用前版。 [流程说明](../../game/README.md) · [洞室预览](../../build/tingyuqu-fs028/preview-cave.png)

实现完成。已分段实测 108 个落脚与通行检查，覆盖出生点往返、无爪路径、取爪回程、浅滩恢复和两条可选支线。暗板可用普通攻击击碎。Windows 包内 41 项整合检查通过，可执行文件启动退出正常。下一步由首次试玩者复核找路和节奏。 [Windows 构建](../../build/tingyuqu-fs028/FastAndSlow.exe)

## FS-029 · 主角地图尺寸与镜头倍率

指挥中心将七窟主角画面、碰撞与攀爬接触范围缩到 50%。碰撞从 22×36 调为 11×18，脚底锚点保持对齐。长枪动作、命中和特效同步缩放。相机从 2.4× 提升至 4.8×，维持相同的屏幕角色尺寸，围场内平滑跟随。调整返景悬窟檐口和观察台边缘，确保半尺寸仍可完成转墙和落井。 [Windows 构建](../../build/tingyuqu-fs029/FastAndSlow.exe)

实现完成。Windows 包内 46 项整合检查通过，主线和两条回访路线的几何检查零失败，另对照实机画面确认站姿相同屏幕尺寸。首轮 Demo 的键盘路线回归通过。下一步试玩评估近镜头下的落点预判和战斗视野。 [画面预览](../../build/tingyuqu-fs029/preview-cave.png)

## FS-030 · 主角移动、跳跃与小怪比例

指挥中心将七窟主角的走、跑、游泳、攀爬和跳跃高度减半。步行与跑步速度为 106 和 159 地图像素/秒。长按跳跃实测升高约 48 地图像素。五种小怪的贴图和碰撞体均减半，涵盖场外与围场。补齐湖井、取爪井、浅滩和围场的过渡石台，调整返景悬窟沉降台的间距和留步时间。

实现完成。主线和两条回访路线的分段几何检查及 Windows 包内 49 项整合检查通过，Windows 可执行文件正常启动。下一步试玩评估放慢后的战斗节奏。 [Windows 构建](../../build/tingyuqu-fs030/FastAndSlow.exe)

## FS-031 · 回滚至 FS-028

指挥中心按要求将现行源码、测试、启动说明和默认导出路径恢复到 FS-028。恢复主角与敌人比例、2.4× 镜头、行动参数和七区地形。保留现有存档。

验证通过。恢复源码导出的包中，16 个涉及回滚的运行脚本与原 FS-028 构建内的 SHA-256 一致。41 项整合检查、主线及两条回访路线的分段检查全部通过。后续以 FS-028 为当前版本。 [Windows 试玩版](../../build/tingyuqu-fs028/FastAndSlow.exe)

## FS-032 · 合并源素材并清理重复副本

指挥中心将三组共 750 个原始文件归入 `assets/源素材`，按王维遗境原型与七窟一环 v2.0 分组。FS-032A 核对重复项和运行依赖，FS-032B 修订首轮提示词和正式地图说明的链接。清理 46 张重复参考图和 18 个重复地图文件，共 82,556,508 字节。素材入口列出七区的机关、地形、敌人和剧情资源位置。 [素材入口](../../assets/README.md)

整理完成。1,092 条后处理记录和 46 条参考图记录的路径全部有效，Godot 导入脚本的 259 个输入齐全，FS-028 的 41 项整合检查通过。

## FS-033 · 七窟素材与地图比例校准

指挥中心负责场景组合、实机画面与交付。FS-033A 校准湖面、石叶转轴与配流机关，FS-033B 校准岩面与闸门，FS-033C 制作灯芯与暗板三态。回声栖洞重绘远景，三处存档灯依石座落地。水穷石窟的断桥采用专用桥面，移除坐石上方两块悬空碰撞，雾散后可望见林景。 [源素材](../../assets/源素材/README.md) · [七区实机画面](../../build/tingyuqu-fs033/七窟实机对照.jpg)

**实现完成，验证通过。** Windows 包内 41 项整合检查、主线及 RA / RB 分段通行测试零失败。已渲染 12 个关卡视角，核对素材目录 1,093 条路径，Windows 可执行文件启动并正常退出。首次玩家的路线辨识度留待盲玩。已交付本地试玩，无待审批事项。 [Windows 构建](../../build/tingyuqu-fs033/FastAndSlow.exe)

## FS-034 · 七区跳台设计校准

设计完成，白盒验证通过。指挥中心调整七区踏面、机关位置和顶板净空，FS-034A 实测 FS-033 角色的满跳高度，FS-034B 重绘总图与分区图，FS-034C 检查实际落脚。主角碰撞为 22×36 px，静止满跳约 95.95 px；关键上跳采用 88–90 px。39 个跳段加上 B 井跨区接台及向西下台，共 41 项通过。本轮交付设计稿，游戏构建仍为 FS-033。后续实装时复核连续跑跳、移动机关时序与战斗压力。 [设计稿](map/听雨渠七区重构/地图说明.md) · [七区速览](map/听雨渠七区重构/images/contact_sheet.png)

## FS-035 · 七区地形与游玩路线重绘

指挥中心完成 v2.2 设计。02 东岸改为一座高 89 px 的巡哨岩台；03 西壁石叶、中央苔脊和门岸组成首探路线，上层悬窟承担回访；04 以水轮机房为中心区分操作、回程与取谱；07 用一座残墩接起两跨。七个房间均重绘并标出等比例人影。 [总图与分区图](map/听雨渠七区重构/images/contact_sheet.png) · [地图说明](map/听雨渠七区重构/地图说明.md)

设计完成，白盒验证通过。使用当前角色进行 45 个跳段、5 条连续步行以及 B 井接台与向西下台两项检查，共 52 项零失败。复核了 9 处双向接口的世界坐标、03 的主光路和回访光路。下一步实装后盲测连续攀跳、移动断根和围场压力。本轮交付设计文件，当前试玩构建仍为 FS-033。无待审批事项。 [通行检查](map/听雨渠七区重构/verify_routes.gd)

## FS-036 · 第 2 轮素材生成稿

指挥中心已按 FS-035 地图重写第 2 轮生成稿，旧稿保留历史入口。新版有 35 条逐区构图和分层提示词、27 条部件与补帧提示词，以及从设计坐标导出的 7 张无字地形底图。59 处相对链接全部可打开，七张底图均为 1280 × 704，七区各有构图、固定地形、远景、中景和近景五项。下一批先生成 03、04 构图，按底图复核岩脊下方与机房下廊。 [v2.2 素材生成提示词](<素材生成/第2轮/听雨渠·七窟一环_v2.2_素材生成提示词.md>)

## FS-037 · 七区素材按景深重写

指挥中心在原文件内替换 FS-036 的 62 个旧提示框，现有 55 条生成指令。七区各有独立远景、中景物件、可游玩近景和一件局部素材；27 组机关、角色与特效也已重写。整房构图改为编辑器叠图验收。已核对 14 条远中景提示均独立于地图输入，43 处链接有效。文稿已交付，出图效果待首批合成检验。 [现行分景生成稿](<素材生成/第2轮/听雨渠·七窟一环_v2.2_素材生成提示词.md>)

## FS-038 · v2.2 成品素材筛选

指挥中心负责场景、界面与归档。FS-038A 逐帧检查主角，FS-038B 检查五类敌人行为与特效，FS-038C 对照 v2.2 地图审查机关分件。原库 1,104 个条目建立逐项记录，选入 353 个，另从现行 Godot 工程补齐 17 个主角图集、特效与着色器文件。 [素材包说明](../../assets/game-ready_v2.2/README.md) · [来源与取舍清单](../../assets/game-ready_v2.2/manifest.json)

整理完成，验证通过。370 个文件逐一比对 SHA-256，一致。Godot 4.7.2 成功加载 26 个 SpriteFrames 和 2 个着色器，237 个图集帧的区域校验通过。新版的独立远中景、围场闸台、T2/T3 竖暗门和东碑转筒列为待补图。当前交付为素材包，后续再将试装件放进 v2.2 场景复核锚点。无待审批事项。

## FS-039 · v2.2 素材质量复核

复核完成。FS-039A 审查角色与锚点，FS-039B 对照机关和踏面尺寸，FS-039C 核查界面、战斗与环境特效。342 张 PNG 的解码、尺寸与 SHA-256 检查通过，237 个图集帧都有可见像素。成品总体可试装，当前优先处理水线、吊台踏面、低檐视觉净空与竹螽声波。独立远中景、围场闸台、T2/T3 竖薄壁和东碑滚筒待补图。 [质量复核](../../assets/game-ready_v2.2/质量复核_FS-039.md)

## FS-040 · 素材修整与待生成清单

指挥中心修正场景分件、复核原库、汇总提示词。FS-040A 完成角色与战斗，FS-040B 对齐湖水、踏面和机关，FS-040C 完成 UI 裁切与状态区分。共修整 109 个文件、新增 1 张右沉降根、移出 10 个可由原库恢复的精选副本。攀跳图集仅保留完整的三帧，第四姿列为补帧。 [素材包说明](../../assets/game-ready_v2.2/README.md)

修整与校验完成。精选包 361 个文件已重建哈希，Godot 独立加载 24 个动画资源和 2 个着色器，验证 228 个在用帧。原提示词改成 29 组缺件清单。后续把修整图按新锚点、UV 和碰撞坐标装到 v2.2，复验低檐遮挡与命中表现。无待审批事项。 [待生成清单](<素材生成/第2轮/听雨渠·七窟一环_v2.2_素材生成提示词.md>)

## FS-041 · v2.2 首批素材出图

指挥中心生成六区远景、暗湖中景及近景对照。FS-041A 生成东岸碑分件，FS-041B 生成 03/04 固定近景，FS-041C 生成围场闸台，FS-041D/E 生成 T2/T3 三态。20 张已选原图、2 张待对位近景已归档。碑壳开孔、薄壁破后三态的开口与各件尺寸通过基础检查。03 井口及 04 桥头与洞缘需对位，02/06 地形试图因错误遮挡归入校验。下一批按提示词生成其余近景、中景、闸叶及动作或特效缺件。 [首批图与归档状态](<../../assets/源素材/七窟一环_v2.2/FS-041/README.md>)

## FS-042 · 六区素材组合与明暗对照

指挥中心合成 02–07 区同机位的原色与调光对照，附暗湖及围场总对照、碑壳与薄壁三态。FS-042A 复核画面层级，FS-042B 核对贴图与世界坐标。原色近岩、远雾亮度接近，远层陶渠易与可走桥混淆。对照版将踏面压进暗岩剪影，以窄亮边、局部光和低反差远景提高人物、飞敌和机关的可读性。 [样张说明与逐区对照](map/听雨渠七区重构/美术试装_FS-042/样张说明.md)

静态美术试装完成。台面和机关根据 v2.2 局部坐标组装，部分近景使用通用湿岩或候选岩面蒙版。后续细化各房间专用岩沿和植被，验证动态视差及场景移动时的读图效果。
## FS-043 · 返景苔窟水彩样张

指挥中心按旧版画稿和 03 区地形完成一张静态画风样张。已目视复核四处主落脚点和底部井口。中台到右岸仍需恢复约 49 px 的留空，待正式拆层时按底图对位。[样张、核对结果与提示词](map/听雨渠七区重构/美术试装_FS-043/样张记录.md)

## FS-044 · 沉月暗湖与封根围场远景重绘

指挥中心按旧版水彩参考重绘截图对应的两个房间。两张 1691 × 930 PNG 均已读回验证，沿用 FS-042 的原色机位和游戏素材完成静态试叠。暗湖月盘独立，围场根系向两侧收拢。原有地面与跳台的颗粒和接缝仍明显。状态为美术样张，尚未接入 Godot。[两区同机位试叠](map/听雨渠七区重构/美术试装_FS-044/双区试叠.jpg)

## FS-045 · 两区全高清试叠
指挥中心从 FS-044 远景和原机位各图层独立导出两张全高清试叠图，已逐张读回验证为 1920 × 1080 无损 PNG。可按原尺寸查看。[沉月暗湖](map/听雨渠七区重构/美术试装_FS-044/02_沉月暗湖_全高清试叠.png) · [封根围场](map/听雨渠七区重构/美术试装_FS-044/06_封根围场_全高清试叠.png)

## FS-046 · v2.2 漫画首批
指挥中心完成 02–07 六张远景及 01 系舟木桩，已复核画幅、透明通道与原图。02、06 已按原机位试叠，输出独立全高清 PNG。近景地形、剩余物件与动作待制作，素材尚待 Godot 动态验证。[本批原图与试叠](../../assets/源素材/七窟一环_v2.2/FS-046_漫画/生成记录.md)

## FS-047 · v2.2 漫画剩余素材
指挥中心统筹中景与贴花；FS-047A 绘制七区地形，B 绘制机关，C 绘制角色与效果。总装复核并修正 03 东岸纹理、薄壁透明边和碑孔。完成清单剩余 44 张，另补 01 漫画远景，共 45 张 PNG。七区实体与底图逐像素相符，三套特效的四帧单格一致，02 和 06 已输出 1920 × 1080 试叠。状态为源素材交付、静态验证通过，Godot 动态装配待进行。[索引与预览](../../assets/源素材/七窟一环_v2.2/FS-047_漫画/素材索引.md)

## FS-048 · 七窟一环 v2.2 可玩版

指挥中心总装与验收，地图、美术和操作分别由 v22_layout、v22_art、v22_feel 协作。已按确认的资源选择接入精选包角色与基础机关，以及 FS-046 / FS-047 漫画场景、机关细节和效果。七区直接使用 v2.2 设计坐标。04 区滴漏螺的巡逻范围已调整，分水阀前留出了操作空间。

- **实现完成**。主线包括净湖、返景石叶、水轮桥、取爪回程、三波围场、坐石和出洞见鱼玄机。两处持爪回访分别结算画页和琴谱。Godot 工程与操作见 [启动说明](../../game_v2.2/README.md)。
- **验证通过**。地图通行 59 项、主线及回访与存档 58 项、键盘与模拟手柄输入各 28 项、敌人接触与命中 57 项。Windows 单文件已启动，以导出包资源复跑流程联测。实机核对七区画面、碑文滚筒、围场镜头与坐石姿势。[七区实机图](../../build/fs048/七区实机.jpg)。
- **等待发布**。当前交付本地 [Windows 试玩版](../../build/tingyuqu-v2.2/FastAndSlow.exe)。本轮无待审批事项。下一步由首次游玩的玩家体验前段读图、围场难度和实体手柄反馈，记录首次到达各存档点的时间。

## FS-049 · 岩肩主路与桥面连续通行修复

2026-11-20，指挥中心负责复现、修复、导出与验收，fs049_route_audit 负责独立连续路线检查。已确认 FS-048 的逐点跳跃验收遗漏了完整主路的通行衔接。

- **实现完成**。截图位置在 01 西侧检修岩肩下方。修复前从 S1 跨两条沟向左走，会停在世界坐标约 (1366.58,1279.94)。岩肩最薄处的通道只有 28 px，角色碰撞高度为 36 px。现将岩肩底部收至局部 y520，留下 56 px 净空。地形绘制使用与碰撞相同的设计多边形，贴图边缘随地形同步变化。
- **相邻问题已修复**。04 主桥原先的单向碰撞面比岸面高 1 px，会漏接步行中的角色，现初始化在 y320，与桥墩齐平。06 井闩移到局部 (509,359) 的可站岩肩。03 的路线明确由 B 承接台直接跳上 L1，04 的检修层起跳点向后移到 (780,576)。工程坐标、设计稿、分区图已同步。
- **验证通过**。先用同一角色从 S1 连续跨沟、穿岩肩进入暗湖、原路返回，修复前 10 项中 1 项失败，修复后 10 项全通过。新增连续路线 84 项通过，覆盖净湖东岸到出洞、桥面双向步行、取爪回程、升降、攀墙和围场跳台。该路线测试在到达对应位置后模拟机关完成与清场，机关和战斗另由 58 项联测覆盖。原逐点通行检查扩为 60 项，全通过。
- **导出包验证通过**。最终 Windows EXE 已实际启动，并以包内资源复跑入口 10 项、连续路线 84 项及联测 58 项，全部退出码为 0。记录位于 [验收目录](../../build/fs049)，另有 [岩肩实机截图](../../build/fs049/01_岩肩净空.png)。
- **等待发布**。本地试玩包已更新为 2.2.1-fs049，窗口标题显示 FS-049。待后续真人试玩确认实际战斗难度。本轮无待审批事项。上一版 EXE 留在 build/fs049/rollback，供必要时恢复。

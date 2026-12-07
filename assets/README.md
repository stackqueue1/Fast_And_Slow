# FastAndSlow 素材入口

| 位置 | 内容 |
| --- | --- |
| [源素材](源素材/) | 生成原图。王维遗境原型的背景、物件、UI 和角色，以及七窟一环 v2.0 的原图，按批次存放。 |
| [后处理素材](game-ready/) | 抠图、修边、锚点、逐帧图和 Godot 图集。成品目录记录了原图来源。 |
| [七窟一环地图说明](../doc/game/map/听雨渠七区重构/地图说明.md) | 总图、七张分区图、门与竖井的连接，以及各房间的玩法。 |
| [Godot 游戏素材](../game/assets/) | 工程加载的贴图、动画和音频。 |

七窟一环的背景和前景按 `01` 至 `07` 及 `out` 查找。下表的目录均以 `game-ready/seven-caves/` 为起点。

| 地图位置 | 素材目录与用途 |
| --- | --- |
| 01 回声栖洞 | `lift-checkpoints/` 的 S1 和 D 井，`trials/` 的 T1 检修龛 |
| 02 沉月暗湖 | `p1-lake/` 的净湖、石碑和浣衣残影，`trials/` 的 T2 |
| 03 返景苔窟 | `p2-light/`、`leaf-states/` 的石叶和光路，`trials/` 的 RA 跑酷与画页 |
| 04 根海悬廊 | `p3-flow/` 的三阀、水箱、配重桥，`trials/` 的 RB 跑酷与琴谱 |
| 05 栖云竖井 | `lift-checkpoints/` 的 S2、攀爬爪、F 门牵索与 H 井盖 |
| 06 封根围场 | `lift-checkpoints/` 的闸门与跳台，`characters/` 和 `animation/actors/` 的敌人与遭遇动效，`trials/` 的 T3 |
| 07 水穷石窟及洞外 | `story/` 的浅滩、坐石、洞口与对话，`lift-checkpoints/` 的 S3，`characters/yu_xuanji/` 的鱼玄机动作 |

接缝与通用岩面在 `terrain/`，界面在 `ui/`。构图、修图和审核参考图保存在源素材。 [参考图目录](源素材/参考图目录.csv)

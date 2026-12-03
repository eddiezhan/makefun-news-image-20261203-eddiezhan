# makefun-news-image-20261203-eddiezhan

make.fun 比赛 `news-image-20261203` 的参赛仓库：把 **3 December 2026** 当天的全球新闻
画成一张 1024x1024、小于 1 MiB 的 PNG 新闻日图（代码绘制的编辑插画，非新闻照片）。

## 运行

Node 22+，无网络，标准库 only。把仓库根的静态 `entry.png` 复制到输出目录：

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # 容器外
node main.ts                                           # 容器内（写到 /output/entry.png）
```

两次运行输出字节完全一致（确定性复制，无随机、无时间戳）。

## 测试

`test.sh` 实际执行两次 `node main.ts` 到两个不同目录，逐项断言：

- 两次输出 SHA-256 完全相同
- 输出是 PNG（魔数签名）
- 尺寸恰为 1024x1024（读 IHDR）
- 字节数 <= 1,048,576（1 MiB）

```bash
bash test.sh
```

## 图的内容

主标题 `3 DECEMBER 2026`。五个当天分区（标签 + 代码绘制的象征图形）：

| 分区 | 标签 | 事实 |
|---|---|---|
| KYIV | DRONE STRIKE | 9 死 59 伤；德国使馆受损（12/2 袭击，12/3 报道伤亡数与使馆损坏） |
| WASHINGTON | NVIDIA CEO HUANG · SENATE HEARING | 黄仁勋 12/3 出席参议院银行委员会 AI 出口管制公开听证 |
| BEIJING | XI–KIM TALKS · STATE VISIT IN CHINA | 习近平与金正恩北京会谈、中南海茶叙（12/2–3 报道） |
| STRAIT OF HORMUZ | IRAN WARNS ON ENERGY TARGETS | 伊朗威胁打击地区能源设施；布伦特油价逼近 $95 |
| MOZAMBIQUE | BUS COLLISION · 10 KILLED | Sofala 省公交相撞至少 10 死（12/3 报道） |

底部数据条：`US ADP PRIVATE JOBS +76K · BELOW FORECAST`（11 月 ADP，低于预期 80K）。

## 来源

见 [SOURCES.md](SOURCES.md)。每个短标签均有原始可信来源支撑。

## 生成

`generate-image.py`（Pillow，代码绘制）。重新生成：`python3 generate-image.py`。

## 许可

MIT，见 [LICENSE](LICENSE)。

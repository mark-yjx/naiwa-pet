# 奶蛙桌宠

一只金黄色、奶油肚皮的奶蛙。思考时，它一只手抵着下巴，另一只手托住手肘，偶尔抬眼看一下。把鼠标移上去，它会立刻眯起眼睛，双手捧着肚子笑。

[在 ChatGPT Pets 领养奶蛙](https://chatgpt.com/s/sharepet_6b0e59f3b670819187b6ef4aa4f16404) · [下载 v1.0.1 完整 ZIP](https://github.com/mark-yjx/naiwa-pet/archive/refs/tags/v1.0.1.zip) · [打开透明图集](spritesheet.png) · [看全部动作](previews/all-states.gif)

| 托腮思考 | 悬停捧腹笑 |
| --- | --- |
| ![奶蛙托着下巴，轻轻抬眼](previews/thinking.gif) | ![奶蛙双手捧腹大笑](previews/belly-laugh.gif) |

## 领养与导入

点上面的领养链接，使用支持 Pets 的 ChatGPT 账号领养这只奶蛙。如果没有自动选中，可以在启用了 Pets 的对话里说「把奶蛙设为我的当前桌宠」。

也可以下载仓库里的 `spritesheet.png` 原文件，作为附件发到启用了 Pets 的对话中，再发送下面这句话。

> 请用 Pets 校验我上传的完整 v2 图集，把它原样创建为我的桌宠「奶蛙」，然后选中它。

## 修改动画

`frames/` 里有 73 张带透明背景的 PNG。每帧为 192 × 208 像素。修改某一帧时保留原画布和脚底位置，可以避免播放时突然跳动。

| 帧目录 | 动作 | 帧数 |
| --- | --- | --- |
| `idle` | 待机 | 6 |
| `running-right`、`running-left` | 向右跑、向左跑 | 每个方向 8 |
| `waving` | 托腮思考 | 4 |
| `jumping` | 这只奶蛙的悬停捧腹笑 | 5 |
| `failed`、`waiting` | 泄气、等待回应 | 8、6 |
| `running`、`review` | 工作中、检查 | 各 6 |
| `look` | 从正上方开始，顺时针每 22.5° 一个视线方向 | 16 |

安装 Python 3.9 或更高版本以及 Pillow，然后在仓库根目录运行以下命令。

```sh
python3 -m pip install Pillow
python3 tools/build_atlas.py
```

输出位于 `build/spritesheet.png`。图集共 8 列、11 行，尺寸为 1536 × 2288 像素。仓库根目录的 `spritesheet.png` 是可直接导入的发布版。

## 使用许可

构建工具使用 MIT 许可证。奶蛙图集、逐帧图片和动画预览公开供下载、领养及个人桌宠使用。详细范围见[许可说明](LICENSE.md)。

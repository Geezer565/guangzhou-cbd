# 珠江初光 · Guangzhou CBD

沿花城广场中轴往南，越过海心沙，在东西双塔之间看广州塔亮灯。

**[在线漫游](https://geezer565.github.io/guangzhou-cbd/)**　·　[下载离线版](https://github.com/Geezer565/guangzhou-cbd/archive/refs/heads/main.zip)　·　[一分钟航拍](https://github.com/Geezer565/guangzhou-cbd/releases/download/v2.0.0/Pearl-River-1080p.mp4)　·　[Blender 工程](https://github.com/Geezer565/guangzhou-cbd/releases/download/v2.0.0/Guangzhou-CBD.blend)

[![暮色里的珠江新城，从花城广场沿中轴南望广州塔。点击进入三维漫游](preview/axis.jpg)](https://geezer565.github.io/guangzhou-cbd/)

*Guangzhou’s Zhujiang New Town, built with Python from OpenStreetMap footprints and custom landmark geometry. Explore 49 viewpoints in WebGL, edit the Blender scene, or render a flight of your own.*

同一套模型有三种看法。浏览器里可以下到桥面看花径，Blender 里可以拆开桥拱、塔楼和街区，拍摄脚本则能让相机沿设定的航线飞过珠江。下面的画面都由项目渲染生成。

## 从江面到街角

![海心桥、喷泉、塔顶和入夜的珠江，两岸航线动态节选](preview/flight.webp)

[《珠江两岸》完整版 · 60 秒](https://github.com/Geezer565/guangzhou-cbd/releases/download/v2.0.0/Pearl-River-1080p.mp4)　从广州大桥附近起飞，**00:08** 降到海心桥，**00:27** 靠近音乐喷泉，**00:33** 看赤岗塔与广州塔同框，**00:46** 从塔顶回望中轴。

| 花城广场 · 从空中看中轴与两侧场馆 | 音乐喷泉 · 降到水池边看交织的水柱 |
|:---:|:---:|
| [![花城广场](preview/huacheng.jpg)](preview/huacheng.jpg) | [![音乐喷泉](preview/fountain.jpg)](preview/fountain.jpg) |
| **海心沙 · 看台、帆屏和岛岸** | **海心桥 · 桥面花径与斜拱吊杆** |
| [![海心沙全岛](preview/island.jpg)](preview/island.jpg) | [![海心桥花径](preview/bridge.jpg)](preview/bridge.jpg) |
| **猎德大桥 · 贝壳形桥塔与主缆** | **赤岗塔 · 古塔和广州塔同框** |
| [![猎德大桥](preview/liede.jpg)](preview/liede.jpg) | [![古今双塔](preview/pagoda.jpg)](preview/pagoda.jpg) |

地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)

## 自己走一遍

桌面版 Chrome 或 Edge 开启硬件加速后，打开[在线版](https://geezer565.github.io/guangzhou-cbd/)。首屏会加载约 68 MB 的模型与贴图。也可以下载 ZIP、解压、双击 `index.html`，断网可用。观看无需 Python 或 Blender。

- 按 **1–7** 依次跳到广场中轴、音乐喷泉、海心沙、海心桥、猎德大桥、赤岗塔和两岸全景。「细节近看」另有 42 个机位。
- 左键拖动旋转，滚轮缩放，右键平移，中键升降。双击回到当前机位。
- 试试「细节近看 → 桥上望江」，切换「暮色」，再开「环绕」。点「净览」隐藏控件，按 **Esc** 恢复。

## 这座城是怎么生成的

[地图轮廓](data/guangzhou.osm.gz)给出了街道、建筑和水系的位置。程序把经纬度换算成以米为单位的局部坐标，向东为 +X，向北为 +Y。广州塔的收腰钢架、海心桥的倾斜拱肋、猎德大桥的索塔分别建模。树木、花丛、车辆等重复物件则共享网格。

这版构建生成约 **325 万个三角面** 和 **27,930 个实例**。网页根据距离切换植被细节。影片另外计算行人步态、车船运动和反射，Blender 中的光照、材质和动画与成片会有差异。

| 想改什么 | 从这里开始 |
| --- | --- |
| 广州塔、东西双塔 | [塔身和观景层](src/towers.py) · [双塔](src/twins.py) |
| 珠江上的桥与岛 | [海心桥](src/haixin.py) · [猎德大桥](src/bridges.py) · [海心沙](src/island.py) |
| 广场、绿化和游人 | [广场](src/square.py) · [花园](src/plaza_garden.py) · [人群](src/people.py) |
| 天空、幕墙和水面 | [天空](src/sky.glsl) · [表面着色](src/surface.frag) · [网页](src/live.html) |
| 镜头、调色与声音 | [十一镜航线](src/flight.py) · [九镜航线](src/flight_river.py) · [调色](src/grade.frag) · [合成配乐](src/score.py) |

### 如何判断像不像广州

我们选取了七段广州实拍作参考，按双塔间距、塔身高度和江岸位置手动调整虚拟相机。比如从广东省博物馆前望过去，实拍中的集散空间更开阔，模型里树木偏密。夜景中，裙楼和街道的灯光也偏弱。

[查看七组机位、实拍出处与建模依据](docs/sources.md) · [查看相机参数](src/pair.py)

这些机位适合对照构图。建筑高度、立面、远景楼群及植被含估算与程序布置，不能用于测绘或工程量算。实拍原片与合成对照片均未随仓库分发。

## 在本地重新制作

已在 Windows、Python 3.13 环境构建。请在仓库根目录执行以下命令。脚本会重写生成文件，手工改过的模型或影片请先另存。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python build.py
```

默认输出 `index.html`，中间文件在 `build/`。生成中文标识和片头需要本机的微软雅黑、宋体与 Arial。按需选择下列输出。

| 命令 | 输出 | 额外要求 |
| --- | --- | --- |
| `python build.py --blender` | 可编辑的 `Guangzhou-CBD.blend`，含 11 段相机动画和配乐 | OpenGL 4.3、`pip install bpy==5.3.1` |
| `python build.py --film` | 《珠江初光》11 镜，4K 和 1080p | OpenGL 4.3、NVIDIA NVENC、FFmpeg |
| `python build.py --river` | 《珠江两岸》9 镜，4K 和 1080p | 同上 |
| `python build.py --compare "路径\Guangzhou2020.webm"` | 7 组实拍与模型分屏，2560 × 1440 | 同上，另需有权使用的[指定版本参考片](docs/sources.md) |

视频输出为 24 fps。可用 `pip install imageio-ffmpeg` 安装 FFmpeg，或通过 `IMAGEIO_FFMPEG_EXE` 指向支持 `h264_nvenc` 和 `libx264` 的可执行文件。修改镜头后，先在完成默认构建的目录里试拍一组首、中、尾帧。

```powershell
cd src
$env:W = "960"
python film.py check 6
```

打开 `build/check6_0.jpg` 至 `check6_2.jpg` 就能看到《珠江初光》的喷泉镜头。镜头编号从 0 开始，修改 [flight.py](src/flight.py) 时请保持全片 60 秒，以匹配配乐。

## 贡献与授权

欢迎提交地标修正。请附上**机位名、截图、偏差位置和可核对的公开资料**，方便在相同视角复查。

[MIT](LICENSE) 适用于源码与文档。原创模型外观、渲染图、影片和配乐采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。地图数据保留 ODbL 1.0，详见[署名、数据来源与许可范围](docs/sources.md)。

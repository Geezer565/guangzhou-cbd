# 珠江初光 · 广州珠江新城
从花城广场的林荫道出发，沿中轴穿过海心沙，再到珠江上看广州塔和东西双塔亮灯。

![猎德大桥暮色](preview/river.jpg)

## 打开漫游
[下载项目](https://github.com/Geezer565/guangzhou-cbd/archive/refs/heads/main.zip)，解压后用桌面版 Chrome 或 Edge 打开 `index.html`。网页自带模型、材质和天空，断网也能使用。首次加载需要解压整座城市，请保持浏览器硬件加速开启。

拖动旋转，滚轮缩放，右键平移，中键升降，双击回到当前视角。底部提供 7 个全景，右上角「细节近看」还有 21 个视角。选择「暮色」点亮广州塔，选择「环绕」自动运镜。

| 花城广场 | 树荫下的步道 |
| --- | --- |
| ![广场游人](preview/plaza.jpg) | ![花径与座椅](preview/garden.jpg) |

## 航拍与模型
[版本下载](https://github.com/Geezer565/guangzhou-cbd/releases)提供成片和可编辑的 Blender 工程。短片共 60 秒，配有原创音乐。00:23 进入花城广场，00:27 贴近树下花径，00:45 从猎德大桥看日落。

网页展示静态人群，影片为广场上的部分行人增加了走动和跑步动作。Blender 工程含十个航拍机位和配乐。影片的动态车船、步态、雾光和倒影由拍摄程序单独绘制，工程直接出图会有所不同。

## 重新制作
仅观看漫游可跳过本节。制作环境为 Windows、Python 3.13、微软雅黑与支持 OpenGL 4.3 的显卡。制作视频还用到宋体、Arial 和 NVIDIA 硬件编码。

```powershell
python -m pip install -r requirements.txt
python build.py
```

可选输出支持单独生成或一起生成。以下命令会重新制作网页、工程和影片。

```powershell
python -m pip install bpy==5.3.1 imageio-ffmpeg
python build.py --blender --film
```

`src/main.py` 组装街区与地标，`src/people.py` 和 `src/streetscape.py` 布置人群与街道，`src/flight.py` 设置航线。坐标以米为单位，北向为 +Y。中间文件放在 `build/`。

## 地图与范围
地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。仓库中的 [地图节选](data/guangzhou.osm.gz) 保留本场景使用的节点、道路和建筑信息，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。场景用于视觉展示。部分楼高、远景楼群、行人、车流和植被为模拟布置。

运镜参考 [ping xiao《广州印象》](https://commons.wikimedia.org/wiki/File:广州印象_2020_4k_timelapse_dronelapse.webm)。画面全部来自本项目模型。

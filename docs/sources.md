# 数据、模型与影像

## 许可范围

- 本项目的 Python、JavaScript、GLSL、HTML 代码和文档采用 [MIT](../LICENSE)。离线 HTML 内嵌的地图和图像按下列条款处理。
- 作者原创的地标外观、渲染图、三维漫游影片和合成配乐采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。转载或改编时，请标注 [Geezer565 · 云游珠江](https://github.com/Geezer565/guangzhou-cbd)、许可链接及所作修改。其他权利人拥有的内容不在此授权范围。
- 地图数据及其衍生数据库仍适用 ODbL 1.0。分发含地图的网页、模型或影像时，请保留地图署名和来源。相关地图节选和处理脚本随仓库提供。
- 工程调用本机字体，未分发字体文件。参考照片、外部影片和第三方文献保留各自的权利与许可。

## 建模依据


底图和建筑轮廓来自工程中的 [OpenStreetMap 节选](../data/guangzhou.osm.gz)，© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，依照 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。公开资料用于校核尺度和外观。未获取实测立面或施工图的部分采用近似建模，模型适合景观展示。部分住宅仍为通用立面，远景楼群、植被、车船和游人含模拟布置。

- 花城广场沿用项目早期版本的模型，含喷泉、木棉花坛、花城汇下沉庭院和林带。相关脚本为 `square.py` 和 `plaza_garden.py`。
- 猎德大桥采用贝壳状索塔，主要跨径按 167 米与 219 米设置，主缆下为 28 对吊索位置，索夹与索股做了视觉简化。参考[桥梁研究资料](https://pubs.cstam.org.cn/data/article/em/preview/pdf/em_851.pdf)和[施工方案中的索塔外形参数](https://www.renrendoc.com/paper/129904699.html)。见 `bridges.py`。
- 海心桥以底图路径放样，主拱按约 198 米跨度、56 米拱高、东倾 10 度建模，分叉引桥与高低步道采用近似曲线。参考[湖南大学土木工程学院](https://ce.hnu.edu.cn/info/1065/10213.htm)、[设计单位资料](https://csdqyfh.ijournals.cn/csdqyfh/news/view/20240721195545001)和[华南理工大学建筑设计研究院项目介绍](https://www.archcollege.com/52974.html)。见 `haixin.py`。
- 海心沙保留西看台和水舞台，补充四桅八面帆屏、花带、引桥和英迪格酒店院落。帆屏采用展开的展示状态。参考[广州城投](https://www.gzccic.com/detail/6.html)、[海心沙广场资料](https://www.gzass.gd.cn/whzc/wenhuasheshi/wenhuaguangchang/124.html)及[东区改造项目](https://huacheng.gz-cmc.com/pages/2023/10/30/SF10994756cb3a120e831743c49a2344.html)。见 `park.py` 和 `island.py`。
- 赤岗塔按底图赤岗塔公园的塔址重建，取八角九级、灰白墙面、朱红倚柱与叠涩檐。塔内暗层及基座雕刻未重建。参考[广州市地方志办公室](https://www.gzsqw.org.cn/c/sdfzpc/ycls/2372.jhtml)。
- 广州艺术博物院以四瓣形体、鳞片幕墙和彩色采光顶表现，幕墙分格作简化。另细化第二少年宫的玻璃入口、珠江城大厦的弧面和风洞。参考[艺术博物院新馆资料](https://huacheng.gz-cmc.com/pages/2023/12/02/2bca308bdc104b0aaecd16a77d867c62.html)和[第二少年宫外观介绍](https://you.ctrip.com/sight/guangzhou152/1482877.html)。见 `landmarks.py`。
- 广州塔广场采用上层公共平台、下沉式中庭和索网天幕，未建地下商铺内景。参考[海珠区政府项目介绍](https://www.haizhu.gov.cn/hzdt/ztlm/tzhz/yshj/yshl/content/post_9823534.html)。见 `southmall.py`。


## 七组参考机位

参考片为 ping xiao [《广州印象 2020》](https://commons.wikimedia.org/wiki/File:广州印象_2020_4k_timelapse_dronelapse.webm)。来源页标注 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)，并提示外部来源的授权尚未由 Commons 审核。仓库和 Release 均未附带实拍片段。请在确认有权使用后自行提供对应版本的本地素材。发布合成结果前请另行核对授权，保留作者、来源、许可及改动说明。

| 合成片起点 | 参考片区间（秒） | 画面对应关系 |
| --- | --- | --- |
| 00:00 | 24.20–28.00 | 沿江东望，西塔、东塔、广州塔从左到右排列 |
| 00:08 | 31.80–34.90 | 从海珠向北，广州塔居中 |
| 00:16 | 40.00–43.20 | 从广场望向广东省博物馆，比较外立面和前场 |
| 00:24 | 108.20–112.90 | 越过省博屋顶，海心沙看台和大剧院分居水道两侧 |
| 00:32 | 102.40–106.90 | 沿花城广场南望，双塔之间可见广州塔 |
| 00:40 | 126.40–130.80 | 从珠江北望东西双塔，比较塔冠、裙楼与广场照明 |
| 00:48 | 142.60–150.45 | 海珠夜景，比较塔身和街道亮度 |

[机位参数](../src/pair.py)根据地标在画面中的位置手动估算，没有使用相机标定或逐帧配准。每段参考素材被缩放并调整到 8 秒，与独立渲染的模型画面并排合成，最后 4 秒显示出处。实拍时的建筑、天气和人流与模型有差异，例如首段实拍里没有海心桥。

[返回项目首页](../README.md)

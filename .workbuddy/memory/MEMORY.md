# 项目长期记忆：OpenCV 学习笔记（csv）

## 用户偏好（重要）
- **教学代码按截图逐行照抄，一步一步来**：不要一次铺完整章，也不要自作主张加 `mpl.rcParams` 字体、`os.chdir`、`plt.savefig`、`print` 统计等“优化”。给定截图就只写截图里那一个文件，等用户发下一段截图再写下一个。
- 文件命名跟截图走：`01hist.py`、`02and_or.py`、`03mask.py`、`04color.py`、`05hist_test.py`……
- 图片路径也跟截图走（截图写 `img/cat.jpg` 就用 `img/cat.jpg`，必要时把素材转存成该名字）。

## 目录约定
- 按章分目录：`1图像处理`、`2图像绘制与变换`、`3图像清晰化`、`4图像分割处理`。
- 第 3 章素材在 `picture/`，第 4 章素材在 `img/`。
- Python 环境：仓库根 `.venv`（Python 3.13 + opencv-python 4.10 + matplotlib 3.11）。跑脚本用 `../.venv/bin/python`，无界面验证加 `MPLBACKEND=Agg`。

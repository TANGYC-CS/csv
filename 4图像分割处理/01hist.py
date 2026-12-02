# 直方图
import os
import cv2
from matplotlib import pyplot as plt
# 以脚本所在目录为基准拼接路径, 避免受"运行目录"影响
img_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img', 'cat.jpg')
# 1 直接以灰度图的方式读入
img = cv2.imread(img_path, 0)
if img is None:
    raise FileNotFoundError(f'图片读取失败, 请检查路径: {img_path}')
# 2 统计灰度图
histr = cv2.calcHist([img],[0],None,[256],[0,256])
# 3 绘制灰度图
plt.figure(figsize=(10,6),dpi=100)
plt.plot(histr)
plt.grid()
plt.show()

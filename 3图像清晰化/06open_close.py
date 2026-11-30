# 开闭运算操作
import numpy as np
import cv2
import matplotlib.pyplot as plt

# 设置正常显示中文和负号（写在画图之前才生效）
plt.rcParams['font.sans-serif'] = ['SimHei', 'PingFang SC', 'Heiti TC', 'Microsoft YaHei']  # 正常显示中文
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 1 读取图像
img1 = cv2.imread("picture/3.png")
img2 = cv2.imread("picture/4.png")

# 2 创建核结构
kernel = np.ones((10, 10), np.uint8)   # 核越大，能处理掉的噪点/缝隙也越大

# 3 图像的开闭运算
# 开运算 = 先腐蚀后膨胀：先削掉细小突出的白色噪点，再把主体长回原尺寸 → 去小白点
cvOpen = cv2.morphologyEx(img1, cv2.MORPH_OPEN, kernel)   # 开运算
# 闭运算 = 先膨胀后腐蚀：先填满小缝隙和黑洞，再缩回原尺寸 → 补小黑洞
cvClose = cv2.morphologyEx(img2, cv2.MORPH_CLOSE, kernel)  # 闭运算

print("原图白色像素占比: %.2f%%" % (100 * (img1.mean(axis=2) > 128).mean()))
print("开运算后:        %.2f%%" % (100 * (cvOpen.mean(axis=2) > 128).mean()))
print("闭运算后:        %.2f%%" % (100 * (cvClose.mean(axis=2) > 128).mean()))


# 统计白色连通域个数：每个孤立噪点就是一个连通域，用它量化「噪点清掉了多少」
def white_blobs(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if image.ndim == 3 else image
    _, bw = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY)
    n, _ = cv2.connectedComponents(bw)
    return n - 1  # 减去背景


print("白色连通域: img1 原图 %d 个 → 开运算后 %d 个" % (white_blobs(img1), white_blobs(cvOpen)))

# 4 图像展示
# matplotlib 期望 RGB，OpenCV 读进来是 BGR，直接 imshow 颜色会颠倒
def to_rgb(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB) if image.ndim == 3 else image

fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(10, 8))

axes[0, 0].imshow(to_rgb(img1))
axes[0, 0].set_title("原图")

axes[0, 1].imshow(to_rgb(cvOpen))
axes[0, 1].set_title("开运算结果")

axes[1, 0].imshow(to_rgb(img2))
axes[1, 0].set_title("原图")

axes[1, 1].imshow(to_rgb(cvClose))
axes[1, 1].set_title("闭运算结果")

for ax in axes.ravel():
    ax.axis("off")

# 保存结果（方便无图形界面时查看）
import os

os.makedirs("save", exist_ok=True)
plt.savefig("save/06open_close_result.png", dpi=150, bbox_inches="tight")

plt.show()

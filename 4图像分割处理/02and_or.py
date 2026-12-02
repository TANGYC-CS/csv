# 逻辑与、逻辑或
import cv2
import matplotlib.pyplot as plt

cat = cv2.resize(cv2.imread('img/3.jpg'), (400, 360))
dog = cv2.resize(cv2.imread('img/4.jpg'), (400, 360))
# 与运算 1 & 1 = 1, 其他为0
# 颜色相对较深，展示两张图片中，灰度值较大的结果
img_and = cv2.bitwise_and(cat, dog)
plt.imshow(cv2.cvtColor(img_and, cv2.COLOR_BGR2RGB))
plt.show()

# 或运算 0 | 0 = 0, 其他为1
# 颜色相对较浅，展示两张图片中，灰度值较小的结果
img_or = cv2.bitwise_or(cat, dog)
plt.imshow(cv2.cvtColor(img_or, cv2.COLOR_BGR2RGB))
plt.show()

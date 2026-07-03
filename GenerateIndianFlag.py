import cv2
import numpy as np


flag = np.zeros((300, 450, 3), dtype=np.uint8)


# Saffron
flag[0:100] = (0,153,255)

# White
flag[100:200] = (255,255,255)

# Green
flag[200:300] = (0,128,0)


cv2.imwrite("IndianFlag.png", flag)
cv2.imshow("Flag", flag)


cv2.waitKey(0)
cv2.destroyAllWindows()
import cv2
import numpy as np


image = np.ones((400,400,3), dtype=np.uint8) * 255

image[:] = (255, 0, 0)

cv2.imshow("Blue", image)

print(image)

cv2.imwrite("Blue.png", image)

cv2.waitKey(0)
cv2.destroyAllWindows()
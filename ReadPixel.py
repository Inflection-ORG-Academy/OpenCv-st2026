import cv2

img = cv2.imread("./Photos/IMG_20260203_152513.jpg")

pixel = img[200,100]

print(pixel)

# cv2.imshow("Pic", img)

# cv2.waitKey(0)
# cv2.destroyAllWindows()
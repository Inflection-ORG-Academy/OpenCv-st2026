import cv2

# Absolute Path
# cv2.imread("C:\Users\DeepakMaurya\Desktop\SummerTraining\Python\OpenCv\Photos\low_Deepak.png")

# Relative Path
image = cv2.imread("./Photos/low_Deepak.png") # Read Image
# print(image)

if image is None:
    print("Image Not Found")

else:
    print("Height : ",image.shape[0])
    print("Width : ", image.shape[1])
    print("Channel : " ,image.shape[2])

    print("Type : " ,image.dtype)
    print("Size : " ,image.size)
    cv2.imwrite("MyCreatedImage.png", image)
    cv2.imshow("Deepak Profile Pic", image) # Show Image
    cv2.waitKey(0)
    cv2.destroyAllWindows()


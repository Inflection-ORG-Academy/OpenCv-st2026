import cv2 as cv

# img = cv.imread("./Photos/newDeepak.png")

# cv.imshow("Profile Pic", img)
# cv.waitKey(0)


# capture = cv.VideoCapture("./videos/dog.mp4")

# while True:
#     isTrue, frame = capture.read()
    
#     cv.imshow("Video", frame)

#     if cv.waitKey(20) & 0xff == ord("d"):
#         break
# capture.release()
# cv.destroyAllWindows()


# Open the default camera
cam = cv.VideoCapture(0)

# Get the default frame width and height
frame_width = int(cam.get(cv.CAP_PROP_FRAME_WIDTH))
frame_height = int(cam.get(cv.CAP_PROP_FRAME_HEIGHT))

# Define the codec and create VideoWriter object
fourcc = cv.VideoWriter_fourcc(*'mp4v')
out = cv.VideoWriter('output.mp4', fourcc, 20.0, (frame_width, frame_height))

while True:
    ret, frame = cam.read()

    # Write the frame to the output file
    out.write(frame)

    # Display the captured frame
    cv.imshow('Camera', frame)

    # Press 'q' to exit the loop
    if cv.waitKey(1) == ord('q'):
        break

# Release the capture and writer objects
cam.release()
out.release()
cv.destroyAllWindows()

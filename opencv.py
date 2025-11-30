import cv2 as cv
import numpy as np

start = None
rectangle = None
vague = 0

def Mouse(event, x, y, flags, param):
    global start, rectangle

    if event == cv.EVENT_LBUTTONDOWN:
        start = (x, y)
        rectangle = [start[0], start[1], 0, 0]

    elif event == cv.EVENT_MOUSEMOVE:
        if start:
            rectangle[2] = x - start[0]
            rectangle[3] = y - start[1]

    elif event == cv.EVENT_LBUTTONUP:
        rectangle[2] = x - start[0]
        rectangle[3] = y - start[1]
        start = None

cv.namedWindow('Image')
 
img = cv.imread('kebi.jpg' )

cv.createTrackbar('Blue', 'Image', 0, 255, lambda x: None)
cv.createTrackbar('Green', 'Image', 0, 255, lambda x: None)
cv.createTrackbar('Red', 'Image', 0, 255, lambda x: None)
cv.createTrackbar('Blur', 'Image', 0, 15, lambda x: None)
cv.setMouseCallback('Image', Mouse)

while True:
    blue = cv.getTrackbarPos('Blue', 'Image')
    green = cv.getTrackbarPos('Green', 'Image')
    red = cv.getTrackbarPos('Red', 'Image')
    vague = cv.getTrackbarPos('Blur', 'Image')

    img1 = img.copy()

    if rectangle is not None:
        x, y, w, h = rectangle
        rectangle1 = img1[y:y+h, x:x+w]

        rectangle1[:, :, 0] = np.clip(rectangle1[:, :, 0] + blue, 0, 255)
        rectangle1[:, :, 1] = np.clip(rectangle1[:, :, 1] + green, 0, 255)
        rectangle1[:, :, 2] = np.clip(rectangle1[:, :, 2] + red, 0, 255)
        if vague > 0:
            blur_size = (2 * vague + 1, 2 * vague + 1)
            rectangle1 = cv.GaussianBlur(rectangle1, blur_size, 0)
        img1[y:y+h, x:x+w] = rectangle1
        cv.rectangle(img1, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv.imshow('Image', img1)

    key = cv.waitKey(1) & 0xFF
    if key == ord('q'):
        break
cv.destroyAllWindows()

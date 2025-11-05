import cv2
import numpy as np

image1 = cv2.imread('Mosaics1.jpg')
image2 = cv2.imread('Mosaics2.jpg')

points_1 = np.float32([[627,9],[576,434],[464,40],[465,414]])
points_2 = np.float32([[100,50],[80,400],[10,80],[15,380]])

M = cv2.getPerspectiveTransform(points_2, points_1)

warped = cv2.warpPerspective(image2, M, (image2.shape[1]*2, image2.shape[0]))

mosaic = warped.copy()
mosaic[0:image1.shape[0], 0:image1.shape[1]] = image1

cv2.imwrite('final_mosaic.jpg', mosaic)
print("Mosaic created successfully!")
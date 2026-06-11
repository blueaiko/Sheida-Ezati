import cv2
import numpy as np

image = cv2.imread('sheida.png')
lane_image = np.copy(image)
gray_scale = cv2.cvtColor(lane_image, cv2.COLOR_RGB2GRAY)
cv2.imshow('result', gray_scale)
cv2.waitKey(0)
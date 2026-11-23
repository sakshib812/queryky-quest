import cv2
import numpy as np
from PIL import Image

# Test inpainting on active-216.webp
img_bgr = cv2.imread('offers.myhubble.money-assets/images/active-216.webp')
h, w, _ = img_bgr.shape

# Watermark is in region x: 510 to 680, y: 345 to 395
roi = img_bgr[340:400, 500:680]
gray_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

# In this region, watermark is bright text against dark background
# Let's find background median
med = np.median(gray_roi)
# Mask pixels that are significantly brighter than background
mask_roi = np.zeros(gray_roi.shape, dtype=np.uint8)
mask_roi[gray_roi > med + 15] = 255
# Dilate mask slightly
kernel = np.ones((3,3), np.uint8)
mask_roi = cv2.dilate(mask_roi, kernel, iterations=2)

# Full mask
full_mask = np.zeros((h, w), dtype=np.uint8)
full_mask[340:400, 500:680] = mask_roi

# Inpaint
inpainted = cv2.inpaint(img_bgr, full_mask, 5, cv2.INPAINT_TELEA)

cv2.imwrite('scratch/amazon_inpainted.png', inpainted)
print('Inpainted amazon saved to scratch/amazon_inpainted.png')


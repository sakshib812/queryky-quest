import cv2

inp = cv2.imread('scratch/amazon_inpainted.png')
roi = inp[340:400, 500:680]
cv2.imwrite('scratch/amazon_inpainted_roi.png', roi)
print('Saved scratch/amazon_inpainted_roi.png')


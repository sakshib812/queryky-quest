import os
import cv2
import numpy as np

src_dir = 'offers.myhubble.money-assets/images'
cards = [211, 216, 219, 230, 233, 236]

out_dir = 'public/giftcards/vouchers'
os.makedirs(out_dir, exist_ok=True)

for c in cards:
    p = os.path.join(src_dir, f'active-{c}.webp')
    img_bgr = cv2.imread(p)
    h, w, _ = img_bgr.shape
    
    # Watermark region: x: 500 to 695, y: 340 to 405
    roi = img_bgr[340:405, 500:695]
    gray_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    
    # We can compute difference from background
    # Most cards have light text on darker background or vice versa
    # Let's inspect median and std of the ROI background
    # Or inpaint the entire watermark bounding box using surrounding pixels!
    # The text '. hubble' is inside x: 520 to 660, y: 350 to 395
    # Let's create a mask for the text pixels
    med = np.median(gray_roi)
    diff = np.abs(gray_roi.astype(float) - med)
    mask_roi = np.zeros(gray_roi.shape, dtype=np.uint8)
    mask_roi[diff > 12] = 255
    
    kernel = np.ones((5, 5), np.uint8)
    mask_roi = cv2.dilate(mask_roi, kernel, iterations=2)
    
    full_mask = np.zeros((h, w), dtype=np.uint8)
    full_mask[340:405, 500:695] = mask_roi
    
    inpainted = cv2.inpaint(img_bgr, full_mask, 5, cv2.INPAINT_TELEA)
    cv2.imwrite(f'{out_dir}/card_{c}_clean.png', inpainted)
    print(f'Processed card {c}')

print('All 6 cards inpainted.')


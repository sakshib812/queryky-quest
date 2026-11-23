import cv2

cap = cv2.VideoCapture('bg_video.mp4')
ret, frame = cap.read()
if ret:
    cv2.imwrite('scratch/video_frame_0.png', frame)
    print('Saved video frame 0, shape:', frame.shape, 'mean BGR:', frame.mean(axis=(0,1)))
cap.release()


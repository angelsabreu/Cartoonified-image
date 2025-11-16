import cv2

cap = cv2.VideoCapture(0)

def cartoonify(frame):
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    gray_blur = cv2.medianBlur(gray, 7)

    edges = cv2.adaptiveThreshold(
    gray_blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, 
    cv2.THRESH_BINARY, blockSize=9, C=9)

    color = cv2.bilateralFilter(frame, d=9, sigmaColor=250, sigmaSpace=250)
    #bilateralFilter - smooths images while preserving edges

    cartoon = cv2.bitwise_and(color, color, mask=edges)
    return cartoon

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cartoon_frame = cartoonify(frame)

    cv2.imshow('Cartoonify', cartoon_frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
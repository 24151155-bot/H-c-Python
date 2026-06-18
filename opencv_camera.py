import cv2
cap = cv2.VideoCapture(0)
print("Đang bật Camera....")
while True:
    ret, frame = cap.read()
    if not ret:
        print("Lỗi")
        break
    blur = cv2.GaussianBlur(frame,(7,7),0)
    gray= cv2.cvtColor(blur, cv2.COLOR_BGR2GRAY)
    ret , thresh = cv2.threshold(gray,90,255,cv2.THRESH_BINARY)
    abc,findct= cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    for cnt in abc:
        if cv2.contourArea(cnt) > 600:
          x, y, w, h = cv2.boundingRect(cnt)   
          cv2.rectangle(frame, (int(x), int(y)), (int(x + w), int(y + h)), (0, 255, 0), 2)
    cv2.imshow("Video",frame)
    if cv2.waitKey(1) == ord('q'):
        break
cap.release() 
cv2.destroyAllWindows() 
   

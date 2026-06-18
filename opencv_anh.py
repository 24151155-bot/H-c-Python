import cv2 
soluong= 0
img= cv2.imread("anhvd.jpg",1)
img_s= cv2.resize(img,(400,300))
gray= cv2.cvtColor(img_s, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray,(5,5),0)
ret , thresh = cv2.threshold(gray,100,255,cv2.THRESH_BINARY)
abc,findct= cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
#img_e= cv2.drawContours(img_d,abc,-1,(255,0,0),2)
#for cnt in abc:
 #     if cv2.contourArea(cnt) > 50:
  #      x, y, w, h = cv2.boundingRect(cnt)   
   #     cv2.rectangle(img_s, (int(x), int(y)), (int(x + w), int(y + h)), (0, 255, 0), 2)
    #    soluong+=1
cv2.imshow("anh_ket_qua", blur)
cv2.imshow("anh_ban_dau ", gray)
print("số vật thể bằng : ", findct)
cv2.waitKey()
cv2.destroyAllWindows()
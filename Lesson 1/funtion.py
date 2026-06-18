
import cv2 
img= cv2.imread("abcd.jpg",1)
img_c = img.copy()
Rectangle = cv2.rectangle(img_c,(50,50),(100,100),(0,255,0),5)
Cricle= cv2.circle(img_c,(60,60),10,(255,0,0),3)
Text= cv2.putText(img_c,"hello",(20,20),cv2.FONT_HERSHEY_COMPLEX,1,(0,0,255),2)
cv2.imshow("ảnh 1", img)
cv2.imshow("ảnh 2", img_c)
cv2.waitKey()
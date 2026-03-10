import cv2
import numpy as np
resim=cv2.imread("plaka.png")
cv2.imshow("plaka",resim)

resim2=cv2.cvtColor(resim,cv2.COLOR_BGR2HSV)
cv2.imshow("plaka2",resim2)


alt=np.array([100,150,50])
ust=np.array([140,255,255])
maske=cv2.inRange(resim2,alt,ust)
resim3=cv2.bitwise_and(resim2,resim2,mask=maske)
cv2.imshow("resim3",resim3)





while True:
    kamera = cv2.VideoCapture(0)
    a,b=kamera.read()
    cv2.imshow("kamera",b)
    kamera.release()
    cv2.waitKey(0)





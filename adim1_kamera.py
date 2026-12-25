import cv2

KAYNAK = 0
kamera = cv2.VideoCapture(KAYNAK)
try:
    while True:
        tamam, kare = kamera.read()
        if not tamam:
            break
        cv2.imshow("Canli Kamera", kare)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    kamera.release()
    cv2.destroyAllWindows()

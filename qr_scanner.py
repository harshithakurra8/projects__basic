import cv2  #opencv-python  #detect and decode builtin QRCode detector

data = cv2.QRCodeDetector()
data = cv2.imread("qr_one.png")  #reads the img file into memory
print(data)
val, point,straight_qrcode = data.detectAndDecode(data)

print(val)

#val - decoded text
#points - coordinates of the QR code corners

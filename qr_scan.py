from pyzbar.pyzbar import decode
from PIL import Image
image = Image.open("qr_one.png")
decoded_objects = decode(image)
print(type(decoded_objects))
for obj in decoded_objects:
    print(obj)
    print("Type:", obj.type)
    print("Data:", obj.data.decode("utf-8"))
    print("Bounding box:", obj.rect)
    print("Polygon:",obj.polygon)
    print("Orientation:",obj.orientation)
    print("Point:",obj.count)

    for point in obj.polygon:
        print(" ",point)
        print("Orientation:",obj.orientation)
        print("Point Count:",obj.count)
#pyzbar - decode only(Accurate , easy to use)

#zxing - decode java based

#pylibdmtx - Decode(Good for Data Matrix)

#qrcode - use for making qrcodes
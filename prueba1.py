import qrcode

img = qrcode.make(input('Ingresa datos: '))

img.save("codigoQR.png")

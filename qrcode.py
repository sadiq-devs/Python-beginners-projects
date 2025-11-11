import qrcode

data = input("Enter the text or URL: ").strip( )
filename = input("Enter the filenane: ")
qrcode = qrcode.qrcode(box_size=15, border=7)
qrcode.add_data(data)
image = qrcode.make_image(fill_color="black", back_color="white")
image.save(filename)
print(F"QR code saved as {filename}")
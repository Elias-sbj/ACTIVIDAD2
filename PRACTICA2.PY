import qrcode

url = "https://www.instagram.com/elias_bautista.j?utm_source=ig_web_button_share_sheet&igsh=ZDNlZDc0MzIxNw=="
qr = qrcode.QRCode(
    version=1,  
    error_correction=qrcode.constants.ERROR_CORRECT_H,  
    box_size=10, 
    border=4,    
)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
img.save("insta.png")

print("QR generado y guardado como 'insta.png'")
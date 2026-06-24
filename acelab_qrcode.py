import qrcode
from PIL import Image

url = "https://www.acelabview.com"

qr = qrcode.QRCode(
    error_correction=qrcode.constants.ERROR_CORRECT_H
)

qr.add_data(url)
qr.make(fit=True)

qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

logo = Image.open("Acelab_logo.JPG")

logo_size = 100
logo = logo.resize((logo_size, logo_size))

pos = (
    (qr_img.size[0] - logo_size) // 2,
    (qr_img.size[1] - logo_size) // 2
)

qr_img.paste(logo, pos)

qr_img.save("acelab_qr.png")


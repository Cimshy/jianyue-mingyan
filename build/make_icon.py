from PIL import Image, ImageDraw, ImageFont

S = 512
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle([26, 26, S - 26, S - 26], radius=118, fill=(247, 244, 237, 255),
                    outline=(214, 206, 190, 255), width=6)
font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 216)
ch = "言"
box = d.textbbox((0, 0), ch, font=font)
w, h = box[2] - box[0], box[3] - box[1]
d.text(((S - w) / 2 - box[0], (S - h) / 2 - box[1] - 34), ch, font=font, fill=(43, 43, 43, 255))
d.line([(S / 2 - 62, S - 92), (S / 2 + 62, S - 92)], fill=(196, 96, 74, 255), width=8)
img.save("icon.png")
img.save("icon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("icon ok")

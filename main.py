"""Eight Arms, One Ramen Pot — draw an octopus chef with Pillow."""
import math
from PIL import Image, ImageDraw

W, H = 1200, 900
img = Image.new("RGB", (W, H), (255, 243, 220))
d = ImageDraw.Draw(img)
# eight arms, each holding a kitchen tool over one pot
for i in range(8):
    x = 180 + i * 120
    d.line([(600, 330), (x, 520 + 40 * math.sin(i))], fill=(214, 90, 120), width=34)
    d.ellipse([x - 26, 500 + 40 * math.sin(i), x + 26, 552 + 40 * math.sin(i)], fill=(232, 120, 150))
# head and chef hat
d.ellipse([430, 130, 770, 470], fill=(232, 120, 150))
d.ellipse([450, 60, 750, 210], fill=(255, 255, 255))
d.rectangle([470, 170, 730, 230], fill=(255, 255, 255))
d.ellipse([520, 300, 570, 355], fill=(30, 30, 40))
d.ellipse([630, 300, 680, 355], fill=(30, 30, 40))
d.arc([550, 340, 650, 430], 15, 165, fill=(30, 30, 40), width=8)
# one ramen pot
d.rounded_rectangle([300, 590, 900, 830], 60, fill=(70, 80, 100))
d.ellipse([300, 545, 900, 660], fill=(250, 205, 110))
for x in range(360, 860, 55):
    d.arc([x, 565, x + 70, 635], 0, 180, fill=(240, 170, 60), width=9)
d.ellipse([520, 560, 610, 630], fill=(255, 255, 255))
d.ellipse([548, 580, 585, 615], fill=(250, 170, 40))
d.text((390, 845), "Eight Arms, One Ramen Pot", fill=(60, 40, 30))
img.save("output.png")
print("saved output.png")

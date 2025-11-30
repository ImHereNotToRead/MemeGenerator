import fonts
from PIL import Image, ImageFont, ImageDraw
top_text = input("Введите верхний текст ")
bottom_text = input("Введите нижний текст ")
print("Список картинок:")
print("1. Кот в ресторане")
print("2. Кот в очках")
nomer = int(input("Выберите картинку "))
image = None
if nomer == 1:
    image = "restaurant.png"
elif nomer == 2:
    image = "glasses.png"
image = Image.open(image)
width, height = image.size
draw = ImageDraw.Draw(image)
font = ImageFont.truetype(, size=70)
text = draw.textbbox((0, 0), top_text, font)
draw.text(((width - text[2]) / 2, 10), top_text, font=font, fill='black')
text = draw.textbbox((0, 0), bottom_text, font)
draw.text(((width - text[2]) / 2, height - text[3] - 10), bottom_text, font=font, fill='black')
image.save("new_meme.jpg")
image.show()

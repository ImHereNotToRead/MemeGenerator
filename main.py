from PIL import Image, ImageFont, ImageDraw
top_text = input("Введите верхний текст ")
bottom_text = input("Введите нижний текст ")
print("Список картинок:")
print("1. Кот в ресторане")
print("2. Кот в очках")
nomer = int(input("Выберите картинку "))
image = None
if nomer == 1:
    image = "Кот в ресторане.png"
elif nomer == 2:
    image = "Кот в очках.png"
image = Image.open(image)
draw = ImageDraw.Draw(image)
font = ImageFont.truetype("arial.ttf", size=20)
draw.text((0, 0), top_text, font=font, fill="black")
draw.text((0, 100), bottom_text, font=font, fill="black")
image.save("new_meme.jpg")
image.show()

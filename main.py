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
imag = Image.open(image)
width, height = imag.size

font = ImageFont.truetype('arialmt.ttf', size=70)
draw = ImageDraw.Draw(imag)



textt = draw.textbbox((0, 0), top_text, font=font)

twidth = textt[2]
tlength = textt[3]


draw.text(((width - twidth) / 2, 10), top_text, font=font, fill='black')



textt = draw.textbbox((0, 0), bottom_text, font=font)

twidth = textt[2]
tlength = textt[3]


draw.text(((width - twidth) / 2, height - tlength), bottom_text, font=font, fill='black')
imag.save("new_meme.jpg")

imag.show()

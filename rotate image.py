from PIL import Image

img = Image.open("example.jpg")
rotated_img = img.rotate(-90)
rotated_img.save("rotated_example.jpg")

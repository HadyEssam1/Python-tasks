
from PIL import Image , ImageDraw

img = Image.open(r"C:\Users\DELL\Pictures\lonely-tree-reflection-3.jpg")
img.save("tree.jpg")
img.show()

box=(0,0,960,2160)
before = Image.open("tree.jpg")
after =before.crop(box)
after.show()


draw = ImageDraw.Draw(img)
draw.rectangle([0,0,960,2160],fill=(0,0,0))
img.save("tree_black.jpg")
img.show()
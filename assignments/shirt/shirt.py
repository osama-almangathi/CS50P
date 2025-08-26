import sys
import os
from PIL import Image, ImageOps


def main():
	extensions = (".jpg", ".jpeg", ".png")

	if len(sys.argv) < 3:
		sys.exit("Too few command-line arguments")
	elif len(sys.argv) > 3:
		sys.exit("Too many command-line arguments")
	elif not sys.argv[1].lower().endswith(extensions) or not sys.argv[2].lower().endswith(extensions):
		sys.exit("Invalid input")
	# elif sys.argv[1].lower().split(".")[1] != sys.argv[2].lower().split(".")[1]:
		# sys.exit("Input and output have different extensions")
	elif os.path.splitext(sys.argv[1])[1].lower() != os.path.splitext(sys.argv[2])[1].lower():
		sys.exit("Input and output have different extensions")
	else:
		try:
			input_image = Image.open(sys.argv[1])
		except FileNotFoundError:
			sys.exit("Input does not exist")

		shirt = Image.open("shirt.png")
		size = shirt.size
		input_image = ImageOps.fit(input_image, size)
		input_image.paste(shirt, shirt)
		input_image.save(f"{sys.argv[2]}")

main()

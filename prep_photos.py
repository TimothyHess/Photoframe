import sys
import os
import subprocess
valid_types = ["png","jpeg","jpg"]
files = os.listdir()
to_convert = []
skipmarker = 0
for file in files:
	for types in valid_types:
		if types in file[-4:] and file not in to_convert:
			to_convert.append(file)

for file in range(len(to_convert)):
	skipmarker = 0
	for outfile in range(len(os.listdir("pic"))):
		outfilestr = os.listdir("pic")[outfile]
		if "".join(to_convert[file].split(".")[:-1]) == "".join(outfilestr.split(".")[:-1]):
			skipmarker = 1
			break
	if skipmarker:
		continue
	print(f"convert {to_convert[file]} -resize 800x480 -gravity center -background white -extent 800x480 -dither FloydSteinberg -define dither:diffusion-amount=85% -remap eink-4gray.png -type truecolor BMP3:output.bmp")
	os.system(f"convert {to_convert[file]} -resize 800x480 -gravity center -background white -extent 800x480 -rotate 180 -dither FloydSteinberg -define dither:diffusion-amount=85% -remap config/eink-4gray.png -type truecolor BMP3:output.bmp")
	os.system(f'cp output.bmp pic/{"".join(to_convert[file].split(".")[:-1])}.bmp')
#os.system("python3 test.py")

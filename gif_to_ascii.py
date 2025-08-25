'''
python3 gif_to_ascii.py
python3 gif_to_ascii.py ./pictures/image.gif
python3 gif_to_ascii.py ./pictures/image.gif scale(int)
'''

from PIL import Image, ImageSequence
import sys
import time

if len(sys.argv) > 2:
    im = Image.open(sys.argv[1], 'r')
    scale = int(sys.argv[2]) # pix per symbol
elif len(sys.argv) > 1:
    im = Image.open(sys.argv[1], 'r')
    scale = 10
else:
    im = Image.open('pictures/asgore_dess.gif', 'r')
    scale = 10

space = " "
color = True
sleep_time = 0.5
frames = []

for frame in ImageSequence.Iterator(im):
    line = ""
    pix_val = list(im.convert('RGB').getdata())
    for i in range(0, im.size[1], scale):
        for j in range(0, im.size[0], scale):
            total_aver = 0
            aver_red = 0
            aver_green = 0
            aver_blue = 0

            pix = pix_val[i * im.size[0] + j]
            luminance = 0.2126 * pix[0] + 0.7152 * pix[1] + 0.0722 * pix[2]

            if (color):
                line += f"\x1b[38;2;{pix[0]};{pix[1]};{pix[2]}m⁙{space}\x1b[0m"
            elif (luminance < 52):
                line += "." + space
                continue
            elif (luminance < 103):
                line += "‥" + space
                continue
            elif (luminance < 154):
                line += "⁖" + space
                continue
            elif (luminance < 205):
                line += "⁘" + space
                continue
            elif (luminance < 256):
                line += "⁙" + space
                continue
        line += "\n"
    frames.append(line)

print(f"Your gif is ready!")
print(f"Number of frames: {len(frames)}")
print(f"Press anything to play it")
input()

for frame in frames:
    print(frame)
    time.sleep(sleep_time)
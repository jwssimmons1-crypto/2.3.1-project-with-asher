#   decode.py - spiral version
#   Note this will not run in the code editor and must be downloaded
# import the required libraries
import tkinter as tk
from tkinter import messagebox
from PIL import Image

# set the max characters per row and message length
CHARS_IN_A_ROW = 8
MAX_CHARS_IN_MSG = 100

# try to open the image file
try:
    im = Image.open("output.png")
except:
    print("ERROR: could not find output.png. Check it exists in the directory with your python files") # if it fails, tell the user and quit
    exit()

# convert the image to RBG mode so we can read the pixel colors
rgb_im = im.convert('RGB')


# find the red anchor stamp and measure block size
block_size = 0
center_row = 0
center_col = 0
detected = False


for i in range(0, rgb_im.height):
    for j in range(0, rgb_im.width):
        r, g, b = rgb_im.getpixel((j, i))
        if r > 200 and g < 100 and b < 100:
            if not detected:
                center_row = i
                center_col = j
            block_size += 1
            detected = True
        if detected and r > 200 and g > 200 and b > 200:
            break
    if detected:
        break


if block_size == 0:
    print("ERROR: could not find red anchor stamp in output.png")
    exit()


# convert pixel coordinates of red stamp top-left corner to the turtle center of that stamp
# The red stamp is block_size pixels wide, so the center is half a block in
center_col = center_col + block_size // 2
center_row = center_row + block_size // 2


# same spiral generator as encoder, and it must match exactly
def generate_spiral_coords(num_points, block_size):
    coords = []
    x, y = 0, 0
    dx, dy = 1, 0
    steps_in_leg = 1
    steps_taken = 0
    leg = 0
    while len(coords) < num_points + 1:
        coords.append((x * block_size, y * block_size))
        x += dx
        y += dy
        steps_taken += 1
        if steps_taken == steps_in_leg:
            steps_taken = 0
            dx, dy = -dy, dx
            leg += 1
            if leg % 2 == 0:
                steps_in_leg += 1
    return coords


total_bits = CHARS_IN_A_ROW * MAX_CHARS_IN_MSG
spiral = generate_spiral_coords(total_bits, block_size)


# read bits along the spiral, skipping index 0 (the red marker)
my_array = []
for index in range(total_bits):
    sx, sy = spiral[index + 1]
    # spiral coords are offsets from center; y is flipped because
    # turtle y goes up but image pixel y goes down
    px = center_col + sx
    py = center_row - sy
    if 0 <= px < rgb_im.width and 0 <= py < rgb_im.height:
        r, g, b = rgb_im.getpixel((px, py))
        if r > 200 and g > 80 and b < 50:  # orange stamp = bit 1
            my_array.append(1)
        else:
            my_array.append(0)
    else:
        my_array.append(0)


# convert bits back to characters
message_as_bits = ''
for bit in my_array:
    message_as_bits = message_as_bits + str(bit)


letter = 0
decoded = ''
for n in range(0, len(message_as_bits)):
    if n % 8 == 0:
        if letter != 0:
            decoded = decoded + chr(letter)
            letter = 0
        letter = int(message_as_bits[n]) * 128 + letter
    elif n % 8 == 1:
        letter = int(message_as_bits[n]) * 64 + letter
    elif n % 8 == 2:
        letter = int(message_as_bits[n]) * 32 + letter
    elif n % 8 == 3:
        letter = int(message_as_bits[n]) * 16 + letter
    elif n % 8 == 4:
        letter = int(message_as_bits[n]) * 8 + letter
    elif n % 8 == 5:
        letter = int(message_as_bits[n]) * 4 + letter
    elif n % 8 == 6:
        letter = int(message_as_bits[n]) * 2 + letter
    elif n % 8 == 7:
        letter = int(message_as_bits[n]) * 1 + letter


# show decoded message in a popup
root = tk.Tk()
root.withdraw()
messagebox.showinfo("Decoded Message", "Your message is: " + decoded)

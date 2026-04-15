#   encode.py - spiral version
#   Note this will not run in the code editor and must be downloaded
# import the required libraries
import tkinter as tk
from tkinter import simpledialog
import turtle as trtl
from PIL import ImageGrab, Image
import PIL

# set the size of each block in pixels
BLOCK_SIZE = 21


# get message from the user
root = tk.Tk()
root.withdraw()
message = simpledialog.askstring("Encode", "Enter your message:")


if not message:
    exit()


# convert message to bits
characters_as_ints = []
for cha in message:
    characters_as_ints.append(ord(cha))


characters_as_bits = []
for integ in characters_as_ints:
    characters_as_bits.append('{0:08b}'.format(integ))


bits_as_ints = []
for index in range(0, len(characters_as_bits)):
    for bit in characters_as_bits[index]:
        bits_as_ints.append(bit)


# generate outward spiral coordinates from center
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


spiral = generate_spiral_coords(len(bits_as_ints), BLOCK_SIZE)


# set up screen and turtle
screen = trtl.getscreen()
screen.setup(1.0, 1.0, startx=0, starty=0)
screen.bgcolor("white")


painter = trtl.Turtle()
painter.penup()
painter.speed(0)


# draw red square anchor at center (spiral position 0)
painter.shape("square")
painter.color("red")
cx, cy = spiral[0]
painter.goto(cx, cy)
painter.stamp()


# draw bits along the spiral using orange triangles
painter.shape("triangle")
painter.color("orange")
for index in range(len(bits_as_ints)):
    sx, sy = spiral[index + 1]
    painter.goto(sx, sy)
    if bits_as_ints[index] == '1':
        painter.stamp()


screen.setup(1.0, 1.0)


# save the image
def create_image():
    root = trtl.getcanvas().winfo_toplevel()
    x0 = root.winfo_rootx()
    y0 = root.winfo_rooty()
    x1 = x0 + root.winfo_width()
    y1 = y0 + root.winfo_height()
    painter.hideturtle()
    PIL.ImageGrab.grab().crop((x0, y0, x1, y1)).save("output.png")


try:
    create_image()
    tk.messagebox.showinfo(message="Your screenshot was captured in the output.png file.")
except:
    tk.messagebox.showinfo(message="Take a manual screenshot of the encoding.\nSave/rename the file to \"output\".\nClose the window when done.")
    trtl.mainloop()


answer = tk.messagebox.askyesno(message="Is your output file correct?")
if not answer:
    tk.messagebox.showinfo(message="Take a manual screenshot of the encoding.\nSave/rename the file to \"output.png\".\nClose the window when done.")
    trtl.mainloop()

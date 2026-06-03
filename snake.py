import tkinter
import random

ROWS = 25
COLS = 25
TILE_SIZE = 25

WINDOW_WIDTH = COLS * TILE_SIZE
WINDOW_HEIGHT = ROWS * TILE_SIZE

class Tile:
    def __init__ (x, y, self):
        self.x = x
        self.y = y

window = tkinter.Tk()
window.title("Snake")
window.resizable(False, False)

canvas = tkinter.Canvas(window, bg="black", width = WINDOW_WIDTH, height=WINDOW_HEIGHT, borderwidth = 0, highlightthickness = 0)
canvas.pack()
window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

snake = Tile(TILE_SIZE * 5, TILE_SIZE *5)
food = Tile(TILE_SIZE * 10 , TILE_SIZE * 10)

velocityX = 0
velocityY = 0

snake_body = []
game_over = False

score = 0


def change_direction(event):
    global velocityX, velocityY, game_over
    if (game_over):
        return
    
    if (event.keysym == "Up" and velocityY != 1):
        velocityY = -1
        velocityX = 0
    elif (event.keysym == "Down" and velocityY != -1):
        velocityY = 1
        velocityX = 0
    elif (event.keysym == "Right" and velocityX != -1):
        velocityX = 1
        velocityY = 0
    elif (event.keysym == "Left" and velocityX != 1):
        velocityX = -1
        velocityY = 0


window.mainloop()
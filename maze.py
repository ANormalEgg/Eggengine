#---------------------------------------------#
#-------MAZE GAME - Created by Dan------------#
#---------------------------------------------#
#-------CREATED:      SUN 11 OCT 2026---------#
#-------LAST UPDATED: SUN 11 OCT 2026---------#
#---------------------------------------------#
#---------------------------------------------#

#---------------------------------------------#
#-------MODULES-------------------------------#
#---------------------------------------------#
import random
import select
import time
import math
import pygame
import sys

#---------------------------------------------#
#-------SCREEN--------------------------------#
#---------------------------------------------#

screen_height = 8
screen_width = 16

grid = []

speed = 1

#---------------------------------------------#
#-------PROGRAM VARIABLES---------------------#
#---------------------------------------------#

is_program_running = True

player_x = 8
player_y = 4
old_player_x = player_x
old_player_y = player_y

def update_variables():
  global player_y, player_x, old_player_x, old_player_y
  
  keypress = ""
  
  if select.select([sys.stdin], [], [], 0)[0]:
    key = sys.stdin.read(1)
    if key == "\x1b":
      key += sys.stdin.read(2)
    #key = up, down, left, right, enter, backspace, space
    if key == "\x1b[A":
      keypress = "up"
    elif key == "\x1b[B":
      keypress = "down"
    elif key == "\x1b[D":
      keypress = "left"
    elif key == "\x1b[C":
      keypress = "right"
    elif key in ("\n", "\r"):
      keypress = "enter"
    elif key in ("\x7f", "\x08"):
      keypress = "backspace"
    elif key == " ":
      keypress = "space"
    #key = a, b, c, d, e, ... z
    elif key.isalpha():
      keypress = key.lower()
    elif key.isdigit():
      keypress = key

    if keypress == "w":
      old_player_y -= speed
    if keypress == "a":
      old_player_x -= speed
    if keypress == "s":
      old_player_y += speed
    if keypress == "d":
      old_player_x += speed
    if keypress == "q":
      termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)

#---------------------------------------------#
#-------MAZE----------------------------------#
#---------------------------------------------#

current_map = 0
is_day = "day"

maze = [
  #0
  [
  [0,0,0,0,0,0,2,2,2,2,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ],

  #1
  [
  [0,0,0,0,0,0,2,2,2,2,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [5,1,1,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [5,1,1,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,4,4,4,4,0,0,0,0,0,0],
  ],

  #2
  [
  [0,0,0,0,0,0,2,2,2,2,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [5,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3],
  [5,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,4,4,4,4,0,0,0,0,0,0],
  ],

  #3
  [
  [0,0,0,0,0,0,2,2,2,2,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,3],
  [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,3],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,4,4,4,4,0,0,0,0,0,0],
  ],

  #4
  [
  [0,0,0,0,0,0,2,2,2,2,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [5,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3],
  [5,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],    
  ],

  #5
  [
  [0,0,0,0,0,0,2,2,2,2,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,3],
  [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,3],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ],

  #6
  [
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,3],
  [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,3],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,4,4,4,4,0,0,0,0,0,0],
  ],

  #7
  [
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [5,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3],
  [5,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,4,4,4,4,0,0,0,0,0,0],
  ],

  #8
  [
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,4,4,4,4,0,0,0,0,0,0],
  ],

  #9
  [
  [0,0,0,0,0,0,2,2,2,2,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [5,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0],
  [5,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,4,4,4,4,0,0,0,0,0,0],
  ],
  
]

maze_types = {
  "bottom middle": [1,2,3,6,7,8,9],
  "top middle": [0,1,2,3,4,5,9],
  "left middle": [2,4,7,9,10,1],
  "right middle": [2,3,4,5,6,7],
}

maze_map = [
  [0,0,0],
]

maze_x = 0
maze_y = 0

#---------------------------------------------#
#-------OBJECTS-------------------------------#
#---------------------------------------------#

def draw_obj():
  global player_y, player_x, old_player_x, old_player_y, current_map, maze_x, maze_y, maze_map, is_day, p_mapx, p_mapy, in_safeplace
  grid = []
  new_map = False
  for y, row in enumerate(maze[current_map]):
    g_row = []
    for x, tile in enumerate(row):
      if old_player_x == x and old_player_y == y:
        if tile != 0:
          player_x = old_player_x
          player_y = old_player_y
          g_row.append(" ⏺ ")
        if tile == 0:
          old_player_x = player_x
          old_player_y = player_y
          g_row.append(" ⏺ ")
        if tile == 2:
          maze_y += 1
          for i in range(len(maze_map)):
            if maze_map[i][0] == maze_x and maze_map[i][1] == maze_y:
              current_map = maze_map[i][2]
              new_map = True
          if new_map == False:
            current_map = random.choice(maze_types["bottom middle"])
            new_entry = []
            new_entry.append(maze_x)
            new_entry.append(maze_y)
            new_entry.append(current_map)
            maze_map.append(new_entry)
          new_map = False
          player_y = 6
          g_row.append(" ⏺ ")
        if tile == 3:
          maze_x += 1
          for i in range(len(maze_map)):
            if maze_map[i][0] == maze_x and maze_map[i][1] == maze_y:
              current_map = maze_map[i][2]
              new_map = True
          if new_map == False:
            current_map = random.choice(maze_types["left middle"])
            new_entry = []
            new_entry.append(maze_x)
            new_entry.append(maze_y)
            new_entry.append(current_map)
            maze_map.append(new_entry)
          new_map = False
          player_x = 2
          g_row.append(" ⏺ ")
        if tile == 4:
          maze_y -= 1
          for i in range(len(maze_map)):
            if maze_map[i][0] == maze_x and maze_map[i][1] == maze_y:
              current_map = maze_map[i][2]
              new_map = True
          if new_map == False:
            current_map = random.choice(maze_types["top middle"])
            new_entry = []
            new_entry.append(maze_x)
            new_entry.append(maze_y)
            new_entry.append(current_map)
            maze_map.append(new_entry)
          new_map = False
          player_y = 2
          g_row.append(" ⏺ ")
        if tile == 5:
          maze_x -= 1
          for i in range(len(maze_map)):
            if maze_map[i][0] == maze_x and maze_map[i][1] == maze_y:
              current_map = maze_map[i][2]
              new_map = True
          if new_map == False:
            current_map = random.choice(maze_types["right middle"])
            new_entry = []
            new_entry.append(maze_x)
            new_entry.append(maze_y)
            new_entry.append(current_map)
            maze_map.append(new_entry)
          new_map = False
          player_x = 13
          g_row.append(" ⏺ ")
        old_player_x = player_x
        old_player_y = player_y
      elif tile == 0:
        if is_day == "day":
          g_row.append(f"{WHITE}███{RESET}")
        elif is_day == "evening":
          g_row.append(f"{YELLOW}███{RESET}")
        elif is_day == "night":
          g_row.append(f"{BLUE}███{RESET}")
      elif tile == 1:
        g_row.append("   ")
      elif tile == 2:
        g_row.append(" ▲ ")
      elif tile == 3:
        g_row.append(" ▶ ")
      elif tile == 4:
        g_row.append(" ▼ ")
      elif tile == 5:
        g_row.append(" ◀ ")
    grid.append(g_row)

  print("+ ──", end="")
  print("───" * (screen_width), end="")
  print("── +")
  for y in range(screen_height):
    print("|   ", end="")
    print("".join(grid[y]), end="")
    print("   |")
  print("+ ──", end="")
  print("───" * (screen_width), end="")
  print("── +")
          

#---------------------------------------------#
#-------OUTPUTS-------------------------------#
#---------------------------------------------#

RED    = "\033[38;5;9m"
GREEN  = "\033[38;5;10m"
YELLOW = "\033[38;5;11m"
BLUE   = "\033[38;5;12m"
GOLD   = "\033[38;5;220m"
WHITE  = "\033[38;5;15m"

RESET = "\033[0m"

#---------------------------------------------#
#-------GAMELOOP------------------------------#
#---------------------------------------------#
def gameloop():
  global is_program_running
  day = 0
  while is_program_running:
    print("\033[2J\033[H", end="")
    update_variables()
    draw_obj()
    time.sleep(0.1)

#---------------------------------------------#
#-------GAMELOOP------------------------------#
#---------------------------------------------#

gameloop()



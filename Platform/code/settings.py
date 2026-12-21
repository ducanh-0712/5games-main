import pygame
from os import walk
from os.path import join, dirname, abspath
from pytmx.util_pygame import load_pygame
from math import sin

WINDOW_WIDTH, WINDOW_HEIGHT = 1280,720
TILE_SIZE = 64 
FRAMERATE = 60
BG_COLOR = '#fcdfcd'

BASE = dirname(dirname(abspath(__file__)))

def path(*parts):
    return join(BASE, *parts)

def import_folder(*parts):
    frames = []
    for folder_path, _, file_names in walk(path(*parts)):
        pngs = [name for name in file_names if name.endswith('.png')]
        for name in sorted(pngs, key = lambda n: int(n.split('.')[0])):
            frames.append(pygame.image.load(join(folder_path, name)).convert_alpha())
    return frames
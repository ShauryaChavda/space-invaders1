import pygame
import math
import random
screenwidth=800
screenheight=500
playerstartx=370
playerstarty=380
enemystartymin=50
enemystartymax=150
enemyspeedx=4
enemyspeedy=40
bulletspeedy=10
collisiondistance=27
pygame.init()
screen=pygame.display.set_mode((screenwidth,screenheight))
bg=pygame.image.load("bgspace.jpg")
pygame.display.set_caption("Space Invaders")
icon=pygame.image.load("ufo2-removebg-preview.png")
pygame.display.set_icon(icon)
playerimg=pygame.image.load("rocket-removebg-preview.png")
playerx=playerstartx
playery=playerstarty

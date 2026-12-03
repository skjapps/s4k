import pygame
from pygame.sprite import Group


# The "screens" of the game, this is the base class.
class Screen:
    def __init__(self):
        # Define common colors
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        # Objects are all sprites or whatever loaded by the screen.
        # to be rendered in order.
        self.sprites = Group()

    def update(self, screen):
        # Default update method, can be overridden by subclasses
        # "Item" to avoid built-in python name
        self.sprites.update()

    def render(self, screen):
        # Default render method, can be overridden by subclasses
        self.sprites.draw(screen)

    def handle_events(self, events):
        # Default event handling method, can be overridden by subclasses
        pass

import pygame
from screen import Screen
from animatablesprite import AnimatedSprite


class IntroScreen(Screen):
    def __init__(self):
        super().__init__()
        self.font = pygame.font.Font('assets/game/fonts/Grand9K Pixel.ttf', 36)
        # Hurry up intro lol
        self.speedup = False

    def render(self, screen):
        screen.fill(self.WHITE)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                self.speedup = True

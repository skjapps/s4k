import pygame
from screen import Screen


class MainMenu(Screen):
    def __init__(self):
        super().__init__()
        self.font = pygame.font.Font('assets/game/fonts/Grand9K Pixel.ttf', 36)
        # self.sprites.add()

    def render(self, screen):
        screen.fill(self.BLACK)
        text = self.font.render("2d pixel platformer", True, self.WHITE)
        screen.blit(text, (screen.get_width() // 2 - text.get_width() // 2, 100))

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    pass
                    # to make some useful thing

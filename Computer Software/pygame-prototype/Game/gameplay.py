import pygame
from screen import Screen
from pygame.sprite import Group
from animatablesprite import AnimatedSprite
# from player import Player


class Gameplay(Screen):
    def __init__(self):
        # Idle sprites
        # self.objects.append(player = Player())
        # BG:
        # Load background images as animated sprites
        super().__init__()
        self.background_blue = (
            AnimatedSprite(sprite_folder='assets/game/sprites/PixelPlatformerArt/Parallax/blue/',
                           size=(640, 480),
                           animation_speed=0.5))
        self.background_dark = (
            AnimatedSprite(sprite_folder='assets/game/sprites/PixelPlatformerArt/Parallax/red/',
                           size=(640, 480),
                           animation_speed=0.5))
        self.rain = (
            AnimatedSprite(sprite_folder='assets/game/sprites/Personal/effects/rain/',
                           size=(640, 480),
                           animation_speed=0.3))
        self.foreground = (
            AnimatedSprite(sprite_folder='assets/game/sprites/Personal/platform/',
                           size=(640, 480),
                           animation_speed=0.5))
        self.player = (
            AnimatedSprite(sprite_folder='assets/game/sprites/PixelAdventure/Main Characters/Pink Man/Idle',
                           size=(128, 128),
                           animation_speed=0.5))
        # self.scene = Group(self.background_blue, self.background_dark, self.rain, self.foreground)

        self.sprites.add(self.background_blue, self.background_dark,
                         self.rain, self.foreground, self.player)

        self.weather = "Dry"

    def render(self, screen):
        # Clear screen
        screen.fill(self.BLACK)

        # Draw background
        if self.weather == "Dry":
            self.background_blue.draw(screen)
        if self.weather == "Rain":
            self.background_dark.draw(screen)
            self.rain.draw(screen)

        # Draw Foreground
        self.foreground.draw(screen)
        self.player.draw(screen)

    def update(self, screen):

        # Update all sprites animation
        self.sprites.update()

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    # show rain
                    self.rain.fade_in(duration=60)  # 1 second duration at 60 FPS
                    self.weather = "Rain"
                if event.key == pygame.K_d:
                    # show rain
                    self.rain.fade_out(duration=60)  # 1 second duration at 60 FPS
                    self.weather = "Dry"

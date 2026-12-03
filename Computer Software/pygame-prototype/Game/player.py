import pygame
import os
from animatablesprite import AnimatedSprite


# Define the Player class
#
class Player(AnimatedSprite):
    def __init__(self):
        # Idle sprites
        super().__init__("assets/game/sprites/PixelAdventure/Main Characters/Pink Man/Idle (32x32).png",
                         num_frames=11, sprite_width=32, sprite_height=32, animation_speed=1)

        # Additional animations for the player
        # Example: walk animation
        self.walk_animation = AnimatedSprite(
            "assets/game/sprites/PixelAdventure/Main Characters/Pink Man/Run (32x32).png",
            num_frames=12, sprite_width=32, sprite_height=32, animation_speed=1)

        # Example: jump animation
        self.jump_animation = SpriteSheetAnimation(
            "assets/game/sprites/PixelAdventure/Main Characters/Pink Man/Jump (32x32).png",
            num_frames=1, sprite_width=32, sprite_height=32, animation_speed=1)

        self.state = "Idle"

    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    self.walk_animation.update()  # Update the walk animation
                    self.image = self.walk_animation.get_current_frame()  # Set the current frame
                elif event.key == pygame.K_SPACE:
                    self.jump_animation.update()  # Update the jump animation
                    self.image = self.jump_animation.get_current_frame()  # Set the current frame
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    # Reset to idle animation when key is released
                    self.idle_animation.update()
                    self.image = self.idle_animation.get_current_frame()


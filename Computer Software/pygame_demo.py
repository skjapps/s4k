import pygame
import os


# ANIMATING WITH SEPARATE IMAGES in FOLDERS
class AnimatedSprite(pygame.sprite.Sprite):
    def __init__(self, sprite_folder=None, size=(32, 32), animation_speed=0.5):
        super().__init__()
        self.sprites = []
        self.sprites = self.load_sprites(sprite_folder)
        self.original_image = self.sprites[0]
        self.image = pygame.transform.scale(self.original_image, size)
        self.rect = self.image.get_rect()
        self.mask = self.generate_mask()  # Generate mask from surface
        self.current_frame = 0
        self.animation_speed = animation_speed
        self.position = self.rect.topleft  # Store the position separately
        self.alpha = 255  # Initial alpha value for fade effect
        self.fade_speed = 5  # Default fade speed
        self.fade_timer = None
        self.fade_direction = None

    def load_sprites(self, folder):
        sprites = []
        for filename in sorted(os.listdir(folder)):
            sprites.append(pygame.image.load(os.path.join(folder, filename)).convert_alpha())
        return sprites

    def animate(self):
        self.current_frame += self.animation_speed
        if self.current_frame >= len(self.sprites):
            self.current_frame = 0
        self.image = self.sprites[int(self.current_frame)]
        # Scale to the current rect size
        self.image = pygame.transform.scale(self.image, self.rect.size)

    def update(self, events=None):
        self.animate()
        # Update rect based on stored position
        self.rect = self.image.get_rect(topleft=self.position)
        self.mask = self.generate_mask()  # Regenerate mask after image change
        self.fade()

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def set_position(self, pos):
        self.position = pos

    def set_size(self, size):
        self.rect = self.image.get_rect(center=self.rect.center)  # Preserve center position
        self.image = pygame.transform.scale(self.original_image, size)
        # Update rect based on stored position
        self.rect = self.image.get_rect(topleft=self.position)
        self.mask = self.generate_mask()  # Regenerate mask after size change

    def set_animation_speed(self, speed):
        self.animation_speed = speed

    def scale_proportionally(self, width, height):
        aspect_ratio = self.rect.width / self.rect.height
        new_height = height
        new_width = int(new_height * aspect_ratio)
        if new_width > width:
            new_width = width
            new_height = int(new_width / aspect_ratio)
        self.set_size((new_width, new_height))

    def generate_mask(self):
        # Create a mask based on the alpha values of the sprite's image
        return pygame.mask.from_surface(self.image)

    def fade(self):
        if self.fade_timer is not None:
            self.fade_timer -= 1
            if self.fade_timer <= 0:
                self.fade_timer = None
                if self.fade_direction == "in":
                    self.alpha = min(self.alpha + self.fade_speed, 255)
                    if self.alpha == 255:
                        self.fade_direction = None
                elif self.fade_direction == "out":
                    self.alpha = max(self.alpha - self.fade_speed, 0)
                    if self.alpha == 0:
                        self.kill()
                self.image.set_alpha(self.alpha)

    def fade_in(self, duration):
        self.fade_timer = duration
        self.fade_direction = "in"

    def fade_out(self, duration):
        self.fade_timer = duration
        self.fade_direction = "out"


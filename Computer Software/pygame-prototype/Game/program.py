# Pygame imports
import pygame

# Accessibility Imports (optional: the game still runs without the ML models,
# webcam or microphone, using keyboard input only)
try:
    from Accessibility import speech
except Exception as e:
    speech = None
    print(f"Speech input disabled: {e}")
try:
    from Accessibility import motion
except Exception as e:
    motion = None
    print(f"Motion tracking disabled: {e}")

# Game Screen Classes
from introscreen import IntroScreen
from mainmenu import MainMenu
from gameplay import Gameplay

# System imports
import sys
import os
import random
import threading
import time


class Program:
    def __init__(self):
        # Set up display with Base resolution
        self.BASE_WIDTH = 640
        self.BASE_HEIGHT = 480

        # Combine flags for scaled and double-buffered (v-sync) mode
        self.flags = pygame.DOUBLEBUF | pygame.RESIZABLE
        # This is the main display - it can be "any" size
        # Should always show game at 640x480
        self.render_screen = pygame.display.set_mode((self.BASE_WIDTH, self.BASE_HEIGHT), flags=self.flags, vsync=1)

        # Create a render surface with the same size as the window
        # this is what everything in the game gets written to (graphics wise)
        self.screen = pygame.Surface(pygame.display.get_surface().get_size())

        pygame.display.set_caption("2d Puzzle Platformer")
        pygame.display.set_icon(pygame.image.load("assets/game/img/icon.png"))  # Set window icon

        # Pygame clock timer
        self.clock = pygame.time.Clock()

        # FPS display font
        self.fps_font = pygame.font.Font('assets/game/fonts/kenpixel.ttf', 16)

        # Create a background surface with the same size as the window
        # Directory containing your image files
        self.image_folder = 'assets/game/img/Borders/'

        # Get a list of all image files in the folder
        self.image_files = [file for file in os.listdir(self.image_folder) if file.endswith(".png")]

        # Pick a random image file
        random_image_file = random.choice(self.image_files)

        # Image.load is a surface
        self.background = pygame.image.load(os.path.join(self.image_folder, random_image_file)).convert_alpha()
        self.background = self.scale_to_fit(self.background, (960, 540))

        # ai
        self.tracking = None
        self.speech_recogniser = None
        if motion is not None:
            try:
                self.tracking = motion.EmotionEyeTracker()
            except Exception as e:
                print(f"Motion tracking disabled: {e}")
        if speech is not None:
            try:
                self.speech_recogniser = speech.RealTimeSpeechRecognizer()
            except Exception as e:
                print(f"Speech input disabled: {e}")
        self.motion_events = []

        # Define colours
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)

    def scale_to_fit(self, surface, target_resolution, integer=False):
        surface_width, surface_height = surface.get_size()
        target_width, target_height = target_resolution

        # Calculate the aspect ratios of the surface and target resolution
        surface_aspect_ratio = surface_width / surface_height
        target_aspect_ratio = target_width / target_height

        # Scale the surface to fit the target resolution while maintaining aspect ratio
        if surface_aspect_ratio > target_aspect_ratio:  # Surface is wider]
            scaled_width = target_width
            scaled_height = int(target_width / surface_aspect_ratio)
        else:  # Surface is taller or equal
            scaled_height = target_height
            scaled_width = int(target_height * surface_aspect_ratio)

        if integer:
            # Adjust the scaled dimensions to be integer multiples of the original dimensions
            scaled_width = (scaled_width // surface_width) * surface_width
            scaled_height = (scaled_height // surface_height) * surface_height

        scaled_surface = pygame.transform.scale(surface, (scaled_width, scaled_height))
        return scaled_surface

    def track_emotion(self):
        self.tracking.run()

    def recognize_speech(self):
        self.speech_recogniser.start_recognition()

    def run(self):
        # Run ai models
        # Start motion tracking and speech recognition in separate threads
        if self.tracking is not None:
            threading.Thread(target=self.track_emotion, daemon=True).start()
        if self.speech_recogniser is not None:
            threading.Thread(target=self.recognize_speech, daemon=True).start()

        # Different screens of the game
        # menu = MainMenu()
        game = Gameplay()
        # intro = IntroScreen()

        # Which screens are shown, in order ascending for which appears first
        # i.e: last item on list is shown top of screen
        displayed_screens = [game]

        while True:
            # Blit the background onto the render surface
            # Calculate position to blit the image at the center of the screen
            image_x = self.render_screen.get_width() // 2 - self.background.get_width() // 2
            image_y = self.render_screen.get_height() // 2 - self.background.get_height() // 2
            self.render_screen.blit(self.background, (image_x, image_y))

            # All events to pass to all screens
            events = pygame.event.get()

            # ai
            self.motion_events = []
            # Visual
            if self.tracking is not None:
                self.motion_events.append(self.tracking.get_current_emotion())
                self.motion_events.append(self.tracking.get_left_eye_position())
                self.motion_events.append(self.tracking.get_right_eye_position())
            # Audio
            if self.speech_recogniser is not None:
                self.motion_events.append(self.speech_recogniser.get_current_word())

            # The display functions
            # Quit for x button
            # Minimum resizable (640x480)
            # Fullscreen...
            for event in events:
                if event.type == pygame.QUIT:
                    # Close all threads
                    if self.speech_recogniser is not None:
                        self.speech_recogniser.stop_recognition()
                    if self.tracking is not None:
                        self.tracking.quit = True
                    pygame.quit()  # Quit Pygame
                    sys.exit()
                if event.type == pygame.VIDEORESIZE:
                    # If the resized display is smaller than 640x480, force the minimum size
                    if event.w < 640 or event.h < 480:
                        new_width = max(event.w, 640)
                        new_height = max(event.h, 480)
                        self.render_screen = pygame.display.set_mode((new_width, new_height), self.flags)
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_F4:
                        # DO NOT PRESS! breaks my lappytoppy
                        pygame.display.toggle_fullscreen()

            # Render all screen due to render
            for screen in displayed_screens:
                # some returned state will be used later...
                # Actions from pygame
                screen.handle_events(events)
                # Update the screen
                screen.update(screen)
                # Draw the screen
                return_state = screen.render(self.screen)

            # Show fps in corner of screen
            text = self.fps_font.render(str(self.clock.get_fps()).split(".")[0], True, self.WHITE)
            self.screen.blit(text, (10, 0))

            # SCALING
            # Scale the main surface to fit the window size
            scaled_surface = self.scale_to_fit(self.screen, pygame.display.get_surface().get_size(), integer=True)
            # Blit the render surface onto the screen
            self.render_screen.blit(scaled_surface,
                                    ((self.render_screen.get_width() - scaled_surface.get_width()) // 2,
                                     (self.render_screen.get_height() - scaled_surface.get_height()) // 2))

            # Show screen
            pygame.display.flip()

            # 60 FPS lock
            self.clock.tick(60)

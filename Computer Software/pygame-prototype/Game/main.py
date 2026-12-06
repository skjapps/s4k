import os
import sys

# Let Game/ modules import the sibling Accessibility package
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pygame
from program import Program

# Run the program
if __name__ == '__main__':
    pygame.init()
    program = Program()
    program.run()

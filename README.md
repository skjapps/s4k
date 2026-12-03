# Switches 4 Kidz (S4K) - Adaptive Controller Project

This repository contains the open-source work from my MEng project (2024) at the University of York, done in collaboration with the William Merritt Disabled Living Centre (WMDLC) in Leeds.

The project developed an open-source adaptive game controller for people with physical disabilities. The controller works with any adaptive switch input and can function as a gamepad, mouse, or keyboard across multiple platforms via Bluetooth.

## Project Background

The "Switches 4 Kidz" project is a long-running collaboration between the University of York and the WMDLC, aimed at creating accessible toys and technology for children and adults with physical and mental disabilities. This specific project focused on developing a game controller and game designed with accessibility as the primary consideration.

The controller supports adaptive switches (via 3.5mm jacks), features an OLED information display, costs under £50 to build, and is completely software-configurable for continuous improvement without hardware replacement.

## Repository Contents

### Controller Hardware
- **Controller CAD Files/** - Autodesk Inventor files for all controller iterations (v1, v2, v3)
  - Current version: `Boxv3laser/` (laser-cut acrylic design, 110 x 80 x 130mm)
  - Includes DXF files for laser cutting and assembly files (.iam)
  - Previous iterations (Boxv2.5laser, Boxv2laserBottomEdge) available for reference

### Controller Software
- **Controller Software/** - Arduino/ESP32 code for the controller
  - Current version: v0.8 (in `bleGamepadworkingv08/`)
  - Supports gamepad, mouse, and keyboard modes
  - Features: Hold timers, double-tap detection, OLED display integration
  - Libraries included in `libraries/` folder
  - Board manager URLs in `additionalboardmanagers.txt`

### Controller Electronics
- **Controller Schematics/** - Electronic circuit diagrams and Wokwi simulation links
  - `WokwiLinks.txt` contains links to online interactive circuit simulations
  - Full schematics for v2/v3 controller available

### Game Development
- **WindowsBuildGame/** - Playable Unity game demo (Windows)
  - Run `2dtest2.exe` to play
  - Accessible puzzle-platformer designed for one-button gameplay
  - Supports controller, keyboard, and accessibility features (head tracking, voice)

### Computer Software
- **Computer Software/** - PC-side code from the project
  - `assistive_input.py` - Assistive input prototype: webcam face/eye tracking (OpenCV, dlib, Keras) and offline voice commands (Vosk) for "left", "right", "button"
  - `PlayerController.cs` - Player controller script from the Unity game
  - `pygame-prototype/` - The original Pygame version of the game, with webcam motion and speech input modules (see its README for setup and missing third-party assets)

### Product Documentation
- **Product Images/** - Photos of controller prototypes and demonstrations

## Quick Start

### To Build the Controller

1. Hardware requirements (approximately £50 in parts):
   - ESP32-DevkitC 38 Pin (USB-C)
   - Generic arcade joystick (5-pin)
   - 0.96" SSD1306 OLED display (I2C)
   - XL6009 Buck-Boost converter
   - 5x 3.5mm jack sockets
   - 9V battery holder
   - 5mm acrylic sheets (2x A4)
   - Misc: breadboard, jumper wires, foam tape

2. Laser cut the panels from `Controller CAD Files/Boxv3laser/` (DXF files)

3. Wire electronics according to schematics in `Controller Schematics/`

4. Flash the code from `Controller Software/bleGamepadworkingv08/` to ESP32 using Arduino IDE

5. Install required libraries from `Controller Software/libraries/`

### To Play the Demo Game

1. Download the entire `WindowsBuildGame/` folder
2. Run `2dtest2.exe`
3. Connect controller via Bluetooth or use keyboard controls
4. Head tracking and voice control are prototyped in `Computer Software/assistive_input.py`

### To Run the Assistive Input Prototype

Requires Python with `vosk`, `pyaudio`, `opencv-python`, `dlib`, `numpy`, `tensorflow`/`keras`, plus a `data/` folder next to the script containing:
- `fer.json` and `fer.h5` (facial expression model)
- `haarcascade_frontalface_default.xml` (OpenCV)
- `shape_predictor_68_face_landmarks.dat` (dlib)
- `vosk-model-en-us-0.22-lgraph/` (Vosk speech model)

These are not included in the repository. The prototype is CPU-heavy and works best with good lighting and a decent webcam.

## Key Features

### Controller
- **Multi-platform compatibility**: Works as gamepad, mouse, or keyboard
- **Adaptive switch support**: All inputs available as 3.5mm jack connections
- **Visual feedback**: OLED screen shows connection status, inputs, and modes
- **Single-switch multi-function**: Hold timers and double-tap for multiple actions from one switch
- **Portable**: Battery or USB powered
- **Software-configurable**: Continuous updates without hardware changes
- **Low cost**: Under £50 in parts

### Game
- **Accessible design**: One-button compatible, slow-paced, no time pressure
- **Visual accessibility**: High contrast graphics, clear UI
- **Alternative inputs**: Head tracking (webcam) and voice recognition support
- **Puzzle-platformer**: Navigate levels, solve puzzles, collect keys

## Technical Specifications

- **Microcontroller**: ESP32-S series (dual-core, Bluetooth 5.0 BR/EDR)
- **Connectivity**: Bluetooth wireless (BLE and Classic supported)
- **Display**: 128x64 OLED (I2C interface)
- **Power**: 9V battery stepped down to 3.3V (92% efficiency converter)
- **Inputs**: 4-direction joystick + 1 action button (all with parallel 3.5mm adaptive switch inputs)
- **Operating modes**: Gamepad (HID), Mouse (HID), Keyboard (HID)
- **Software**: Arduino-compatible C++ (ESP32 framework)

## Project Status

The project successfully met its objectives:
- Developed working adaptive controller (3 iterations, 8 software versions)
- Created accessible game demo
- Completed user testing with WMDLC (ethics approval granted)
- Full documentation and open-source release
- Under budget (£150 allocated, ~£50 spent per unit)

## Future Development

This is intended as an evergreen project. Future improvements could include:
- Wired USB-HID support (not just Bluetooth)
- iOS/iPad optimization and testing
- Configuration app for end-users
- Additional keyboard layouts and input schemes
- More accessible game content
- Community-driven feature requests

## Ethics and Testing

Full ethical approval obtained from University of York Physical Sciences Ethics Committee (PSEC) on 12/04/2024. User testing conducted with informed consent at WMDLC.

## Open Source

All code, CAD files, schematics, and documentation in this repository are freely available for use, modification, and distribution. The goal is to make assistive technology accessible to everyone who needs it.

Anyone who contributes to this project (testing, feedback, features) will be credited. This is a community project, not a commercial product.

## Contact

Srikanth Jakka  

For collaboration, testing opportunities, or questions about the project, feel free to reach out.

## Acknowledgements

Thanks to my project supervisors at the University of York, the staff at the William Merritt Disabled Living Centre (WMDLC), and the PET Technical Support Staff for their support throughout this project.

## License

This project is licensed under the GNU General Public License v3.0 - see [LICENSE](LICENSE). You are free to use, modify, and redistribute it, provided derivative works are also released under GPLv3.

Third-party libraries bundled in `Controller Software/libraries/` remain under their own licenses.

---

**Note**: This project prioritizes accessibility and user needs over commercialization. The vision is to create a universal interface between adaptive switches and modern technology that continuously improves based on community feedback.
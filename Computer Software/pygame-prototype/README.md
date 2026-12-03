# Pygame Prototype

The first version of the S4K accessible game, written in Python with Pygame. It was later rebuilt in Unity (see `WindowsBuildGame/` and `../PlayerController.cs`). It's kept here because it shows the accessibility input integration:

- `Game/`: game screens (intro, main menu, gameplay), animated sprites, player
- `Accessibility/motion.py`: webcam face/eye tracking and emotion detection (OpenCV, dlib, Keras)
- `Accessibility/speech.py`: offline speech commands (SpeechRecognition + PocketSphinx)

The final combined assistive input script, which uses Vosk instead of PocketSphinx, is `../assistive_input.py`.

## Running

Run from this folder so the relative `assets/` paths resolve:

```
pip install -r requirements.txt
python Game/main.py
```

`Game/program.py` imports `speech` and `motion`, so add `Accessibility/` to `PYTHONPATH`, or copy those two files into `Game/`.

## Assets not included

Only assets that are free to redistribute are in this repository. To run the game you need to supply the following yourself (or swap in your own art):

| Path | What it was | Why it's missing |
|---|---|---|
| `assets/game/fonts/Grand9K Pixel.ttf` | Pixel font | License not confirmed |
| `assets/game/img/icon.png` | Window icon | Source unconfirmed |
| `assets/game/img/Borders/*.png` | 1920x1080 decorative screen borders | Third-party, not redistributable |
| `assets/game/sprites/PixelPlatformerArt/` | Parallax backgrounds, tilesets, sprites | License not confirmed |
| `assets/accessibility/fer.json`, `fer.h5` | Facial expression recognition model | Third-party model |
| `assets/accessibility/haarcascade_frontalface_default.xml` | OpenCV face cascade | Ships with OpenCV (`cv2.data.haarcascades`) |
| `assets/accessibility/shape_predictor_68_face_landmarks.dat` | dlib 68-point landmark model (~100MB) | Download from dlib.net |

## Asset credits

- `assets/game/sprites/PixelAdventure/`: [Pixel Adventure](https://pixelfrog-assets.itch.io/pixel-adventure-1) by Pixel Frog, CC0
- `assets/game/sprites/Personal/`: original art made for this project

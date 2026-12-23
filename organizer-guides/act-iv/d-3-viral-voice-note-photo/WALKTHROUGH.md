# D-3 The Viral Voice-Note Photo · Beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d3-v1.0.0/D-3-viral-voice-note-photo.zip).

Organizer copy. This guide contains the answer.

## 1. Open the evidence

Extract the player ZIP into an empty folder. Open `START-HERE.html` in a browser and look at the shrine illustration. The brief says the note is inside the pixels. The voice note gives the case context. `ambalam.png` is the only evidence you need.

## 2. Read the smallest bits

Each pixel has a red, green, and blue number between 0 and 255. Each number is stored as eight bits. Changing bit 0 changes that number by only 1, which lets this exercise store a few bytes with no obvious change to the picture.

1. In **Offline pixel reader**, choose the extracted `ambalam.png`.
2. Set **Bit position** to **0 · Smallest**. Try **Red** and click **Read text preview**. The preview does not contain a readable note.
3. Change **Colour channel** to **Green** and click **Read text preview** again. The reader takes one bit per pixel from left to right, starting at the top left. It combines each group of eight bits with the first bit as the highest-value bit of the text byte.
4. Read the recovered note.

```text
NZ-03 / COURIER NOTE
File the paper lamp sketch with archive card PAPER-LAMP.
Receipt: flag{pixels_carry_secrets}
```

## 3. Submit the flag

Copy **`flag{pixels_carry_secrets}`** exactly, including the braces. **PAPER-LAMP** is the fictional archive reference. The flag is the receipt below it.

If the file picker fails, extract the ZIP first and use the original PNG. The file picker reads the image on your device. Reopen the brief in a browser with JavaScript enabled if the reader is unavailable.

## Optional terminal replay

With Python and Pillow already available, save this code as `read_note.py` beside the extracted `ambalam.png`. Run `python read_note.py` from that folder. On a system where Python is named `python3`, use `python3 read_note.py`.

```python
from pathlib import Path
from PIL import Image

with Image.open(Path(__file__).with_name("ambalam.png")) as picture:
    bits = []
    for index in range(192 * 8):
        x, y = index % picture.width, index // picture.width
        green = picture.getpixel((x, y))[1]
        bits.append(str(green & 1))

binary = "".join(bits)
data = bytes(int(binary[i:i + 8], 2) for i in range(0, len(binary), 8))
print(data.split(b"\0", 1)[0].decode("ascii"), end="")
```

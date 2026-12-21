# A-4 Bus Stand Recording walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a4-v1.0.0/A-4-bus-stand-recording.zip).

Organizer and teaching copy. Contains the answer.

## Before you begin

Use the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a4-v1.0.0/A-4-bus-stand-recording.zip). A browser and a local audio tool with a spectrogram view, such as Audacity or Sonic Visualiser. A spectrogram shows which sound frequencies are present over time.

**Access for every step:** Open the supplied files on your device. No username, password, or token is required. Use any search text and record references shown in the steps.

## Solve the challenge

1. Extract the ZIP and open `START-HERE.html`. The brief is titled **Bus Stand Recording**. Open `busstand.wav` in the audio tool. Keep the full WAV from the ZIP.
2. Listen once for context. You can hear traffic and engine sounds. Change from waveform view, which shows sound level, to spectrogram view, which shows the sound's frequencies.
3. In Audacity, open the track menu and choose **Spectrogram**. If the markings are faint, open **Spectrogram Settings**, try a window size of 2048–4096, and set the maximum frequency around 16,000 Hz. In Sonic Visualiser, open **Pane → Add Spectrogram**.
4. Inspect about **3–9 seconds** in the **7–15 kHz** band. The two characters drawn side by side read **5B**. The two bright shapes should read 5 and B in sequence.
5. Return to the brief and open the bundled timetable. Filter for **5B**. The matching row starts at **Kottayam** and ends at **Alappuzha**. The column labelled **Terminus (Last stop)** gives the destination.
6. Use the route and last stop in the flag format from the brief. Lowercase the route and the place name.

## Flag

`flag{route_5b_alappuzha}`

Use the local organizer run sheet for blind playtests and the local organizer answer key for scoring and evidence notes.

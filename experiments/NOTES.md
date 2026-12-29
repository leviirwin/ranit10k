# Format experiments (made 2026-12-28)
Ten prototypes. On 2026-12-29 at 02:32 Levi said he approves them all but some had frame rate problems. All re-rendered at 60 fps with smoother motion. **Final posts (caption, date) still need his typed go in the setup conversation.**
Treat his ratings as one opinion, not proof: use them to choose what to test first, then let real numbers decide.

| # | Tests | Topic | Length | Levi's view |
|---|---|---|---|---|
| x01 | Voiceover, word-by-word captions | Your friends have more friends than you | 32 s | |
| x02 | "Watch it learn" | Dots learn a route over 150 attempts | 20 s | |
| x03 | Live battle, pick a side | Rock, paper, scissors | 20 s | |
| x04 | Pick a colour, race to the finish | Marble race with real physics | 20 s | |
| x05 | 7-second loop | A shuffled deck's order is new | 7 s | |
| x06 | Story as a text chat, with a joke | 1-2-3-4-5-6 on the lottery | 21 s | |
| x07 | Quiz against the clock, bright colours | Three questions from our own sims | 20 s | |
| x08 | Slow and personal | Months left between 18 and 80 | 26 s | |
| x09 | Challenge, then a satisfying reveal | Beat the flood through a maze | 20 s | |
| x10 | Hand-drawn cartoon | Why you have odd socks | 22 s | |

Notes
- Render at 60 fps from now on (default in `lib/kit.py`). Interpolate between simulation steps, or motion looks jerky.
- Voice is Kokoro, free and offline: `pip install kokoro-onnx soundfile`, plus `kokoro-v1.0.int8.onnx` and `voices-v1.0.bin` from the kokoro-onnx GitHub release `model-files-v1.0`, in `~/tts`. See `speak()` in `lib/kit.py`.
- x10 needs the Patrick Hand and Permanent Marker fonts (google/fonts on GitHub) in `~/.fonts`.
- x03 and x04 show one run picked for being exciting, so never call them typical.
- x08 assumes 8 h sleep, 40 h work to 67, 4.5 h chores and travel, 4 h phone a day.

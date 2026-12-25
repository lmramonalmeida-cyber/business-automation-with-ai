# business-automation-with-ai

Tools that make the Instagram posts for Capital Construction Team LLC.

**This repository is public.** Do not add client documents, contracts, prices, addresses, passwords or keys.

| Folder | What is in it |
| --- | --- |
| `instagram/final` | Finished posts: the CAR-0101 carousel (v8) and the REEL-2812 video (v5) |
| `instagram/carousel` | Script and background images for the carousel |
| `instagram/reel` | Script, narration, music and caption style for the Reel |
| `instagram/kit` | Older template kit (cards and animated scenes) and the logo |

## Make the carousel

Needs Node.js and Playwright with Chromium.

```bash
cd instagram/carousel && npm install && node render.js
```

The images are saved in `instagram/carousel/out`.

## Make the Reel

Needs Python with NumPy, ffmpeg and the Inter font. Three files are not in this repository and must be placed in `instagram/reel` first:

- `in.mp4` and `out.mp4`: the original job-site clips, inside and outside
- `mix.wav`: `voice.mp3` mixed with the music that `music.py` creates

```bash
cd instagram/reel && python3 make_reel.py
```

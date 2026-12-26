---
name: poster-reel
description: The user's preferred edit style for reels and TikToks since Dec 2026 - editorial motion posters (cream / black / red), black-and-white cutout of the speaker, giant Arabic keywords, 3D objects, camera pans with motion blur. Use whenever they ask to edit a reel, TikTok, short or vertical video ("edit", "montage", "dirli reel", "kima had style"), unless they name another style.
---

# Poster reel

Taken from a reference reel the user chose. Copy the editing language only: never the
reference's person, words, name or handle. Reply in Algerian Darija, Latin letters.

## Look
- Every idea is a full-screen poster, 1-3 s each. Rotate three backgrounds, never the same one 3 times:
  cream #EDE6D6 (ink #26211F), black with a burgundy glow, solid red #BD1232.
- Only these colours. Footage and 3D objects are grey/chrome, with ONE red part.
- Type: Almarai. Small words light (300), important ones ExtraBold, one giant keyword per
  poster (red on cream, glowing white on black), stretched with kashida.
- Cream posters get a hairline header: name / topic / number. Behind some posters, the keyword huge, blurred and faint.
- Light film grain and vignette.

## Speaker
- Black-and-white cutout in front of a red disc (cream), fading out at the bottom (black), or on plain red.
- Where the matte is dirty (busy background, second person), use the round framed portrait or an object poster.
- Lips stay in sync: always the frame of the current time. Never alter the face or body.

## Motion
- Words arrive exactly when spoken: blur to sharp + small rise, 0.2 s. They stay until the poster ends.
- Between posters the camera pans to the next one (left, right, up, down, varied), 0.44 s, strong directional
  blur, starting 0.27 s before the first word. One hard cut + shake for the punchline.
- Every noun gets a 3D object, counter, stamped X, countdown ring or comment card.

## Sound
Voice in front, about -14 LUFS. Whoosh on pans, low hit on keywords, ticks on counters. No unlicensed music.

## Build
1. `engine/setup.sh <workdir in scratchpad> <video>` (needs github.com, npm, pip; Whisper models need
   huggingface.co and us.aws.cdn.hf.co).
2. Transcribe with word timestamps (faster-whisper large-v3-turbo, `ar`), correct the Darija by hand,
   and tell the user which words are uncertain.
3. Set `cuts` (scene-change frames) and W/H in `matte.py`, run it to get `mask.mkv`, look at a contact sheet of the matte.
4. Export frames named by frame number, 30 fps: `cut/%04d.png` (grey + alpha) for clean ranges, `raw/%04d.jpg` (grey)
   for round portraits. ffmpeg: `-fps_mode passthrough -frame_pts 1`.
5. Rewrite `scenes.js` for the new script; it is the only file that must change per video. The version here is the
   Bilux example. Labels in `v.html` (header names, comment text, counter times) also need updating.
   Add objects in `obj.js`, then re-bundle with esbuild.
6. `node rend.js 45,110,300 list chk` for test frames; check them, then render ranges in 4 parallel processes
   (`node rend.js 0 265 out` ...).
7. Adapt the times in `sfx.py`, mux with ffmpeg, check a 2 fps contact sheet and loudness, send the MP4.

Keep key content above the bottom 20% and out of the right 12%. Never invent offers, prizes or numbers presented as facts.

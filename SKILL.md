---
name: stickman-animation
description: Make stickman animations and cartoon Shorts (or longer videos) with Claude, all in code - the story skeleton, a tested cut counter, the "boring picture" prompt for good 3D models, a map check for whole places, a small winter street to start from, and a list of things to check before you post. Use when someone wants to make a cartoon, stickman or 3D story video with code, wants to know how often a video cuts, wants a street or a place for a video, or wants to check a film before posting it.
---

# Stickman Animation with Claude

Everything in this folder is free to use and to change. It was written for this skill; there is no paid pack inside. The people in `street/people.js` have five moods, six things to do with their hands, three kinds of hair, and they can walk and talk. Change them, or build your own.

## What is in here
| File | What it does |
|---|---|
| `references/skeleton.md` | the story skeleton and a work sheet |
| `references/picture-prompt.md` | the boring picture: the prompt for a good 3D model |
| `references/look-at-your-work.md` | the list of things to check |
| `tools/cut_counter.py` | counts real cuts; a fast camera swing is not a cut |
| `tools/map_check.mjs` | the map inspector: walks over your plan and complains |
| `tools/pictures.mjs` | takes pictures of the page, or makes the whole film |
| `street/map.js` | the plan: roads, houses, people, car, light, camera. Change this first |
| `street/` | the rest of a small winter street with a red car, a railway crossing and two people |

You need: Node 22 or newer, Python 3 with numpy, ffmpeg, Chrome, and the internet (the page loads three.js). A graphics card makes it fast; without one it works, but slowly. A voice is not included: use your own voice or a voice service.

Run every command from this folder. If `python` is not found, write `python3`.

## First run (do this before anything else)
```
python tools/cut_counter.py --selftest
node tools/map_check.mjs street/map.js
node tools/pictures.mjs street 1,6,10.4
```
You should see `SELF TEST OK`, `MAP OK`, and three pictures plus `pictures/sheet.jpg`. Open the sheet and look at it. If one of the three fails, fix that first.

**Making a Short?** Then add `--w 1080 --h 1920` to EVERY picture command, also here. The upright film has its own camera line (`cameraTall` in `street/map.js`), so a good wide picture says nothing about it.

## Start here: ask first
Before step 1, ask the person these things, all in one short message. If they already told you, don't ask again.
1. Which video do you admire? (a link or a file: you learn its rhythm from it, never its story, pictures or people)
2. What is one idea of your own?
3. Upright (a Short) or wide?
4. How long?
5. Your own voice, or one from a voice service?

If they gave a file, count its cuts first (`python tools/cut_counter.py film.mp4 --sheet`) and tell them the number. Then start with step 1.

## The seven steps
Work in this order. After each step, show the person what you have and let them choose. The idea and the last listen belong to the person, never to you.

**1. The idea.** Find ten everyday things that people already like to watch. For each: one line, why someone would stop, and the true fact in it. Look the fact up and keep the link. The person picks.

**2. The script.** Read `references/skeleton.md`. Fill in the work sheet first, then write about 230 words. Read it aloud.

**3. The voice.** Record it or have it made. Cut long pauses, but only where it is really silent. Then write down the start time of every word (most voice services and speech-to-text tools give these times). From now on the pictures follow the words: when the voice says "train", the train comes.

**4. A boring picture first.** For every hard thing (car, truck, machine, main person) use `references/picture-prompt.md`. Build it from the picture, take pictures of your model, compare, and fix it at least twice.

**5. The place.** Draw the map before any 3D:
1. Change `street/map.js`: roads, houses, trees, lamps, people, the car and its colour, the light, the length, the camera. Numbers are metres. North is -z.
2. Run `node tools/map_check.mjs street/map.js draw`. It prints the plan as letters and every fault: a house on the road, a door to nowhere, an empty side, a camera that flies through a house. It also tells you who is hidden or outside the picture where the camera stops.
3. Fix the MAP until it says `MAP OK`. If a wish does not fit (a house where a road is), move it to the nearest free place and tell the person. Only then touch the 3D in `street/street.js` (houses, car, things) or `street/people.js`.
4. Add the small things at the end: `fill` (crates, barrels, little trees along the whole road), `fences`, `strings` of lights, a bench, a bike someone forgot. They make it a place. No plain wall, no empty side, something close to the camera.

**6. The camera.** Stay in one place. Swing to the next thing in less than a second, then rest one or two seconds and let people act. Cut only to a new place: about 2 cuts every 10 seconds. A cut is a camera line with `'cut'` at the end: `[10, -20, 2, 5.5, -30, 2.4, -9, 'cut']`. Write it in `cameraTall` too. Check yourself with `python tools/cut_counter.py film.mp4 --sheet`.

**7. Give it eyes.** You write the code, but you do not see the film until you look. Read `references/look-at-your-work.md` and do all of it. Take pictures, open them, write down what is wrong, fix the three worst faults, look again.

## Making the film
```
node tools/pictures.mjs street --film film.mp4 --w 1080 --h 1920
```
Leave out `--w` and `--h` for a wide film. If you have a voice, add `--sound voice.wav`. The length is `seconds` in `street/map.js`.

Try two seconds first (`--from 3 --to 5`) and tell the person how long the whole film will take. One minute is about 1,800 pictures.

Every page you build must keep four things, so that the tools work: `window.READY`, `window.DUR`, `window.render(t)`, `window.grab()`. The same second must always give the same picture: use the time `t` for everything that moves, never `Math.random()` and never the clock.

## Prove your numbers
When you measure something, first measure something you already know. The cut counter was tested on four of our own films, where we know every cut: it found 133 of 134. A simple counter found 80 to 665 cuts in the same films, where 25 to 45 are real. If you write a new measuring tool, test it like that and show the result before anyone believes it. `--known 3.1,5.5,7.4` does it for the cut counter.

What it cannot do: when the whole picture goes black, or something big fills the picture for a moment, it may count a cut too many. Look at the sheet.

## Be fair
- Learn the rhythm from big channels. Do not take their characters, pictures, music or stories. YouTube can take the ad money from a whole channel for copying without real changes: https://support.google.com/youtube/answer/1311392
- Something invented is not history. Say so in the description.
- Use only music, sounds and voices that you may use.

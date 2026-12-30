# Stickman Animation: a free skill for Claude

**Make stickman animations and cartoon Shorts with Claude, all in code.** You bring one idea. Claude writes, builds, looks at its own work and fixes it.

[![Watch the video](docs/video.jpg)](https://www.youtube.com/watch?v=WcXpPfQ3msc)

This is the skill from the video **[How to Make Animated Shorts Like Ricks Clips With Claude](https://www.youtube.com/watch?v=WcXpPfQ3msc)**. New here? Watch the video first, then come back. (In the video the skill still has its first name, "cartoon shorts". It is the same skill.)

**On this page:** [What you get](#what-you-get) · [What you need](#what-you-need) · [Install](#install) · [First run](#first-run) · [Make your first Short](#make-your-first-short) · [Use only one tool](#use-only-one-tool) · [Change the street](#change-the-street) · [Make the film](#make-the-film) · [Help](#help) · [Questions](#questions)

## What you get

![Everything in the skill](docs/whats-inside.jpg)

| | What it does | File |
|---|---|---|
| **Story skeleton** | what happens when in many hit Shorts, with a work sheet | [skeleton.md](references/skeleton.md) |
| **Cut counter** | counts the real cuts in any film. A fast camera swing is not a cut | [cut_counter.py](tools/cut_counter.py) |
| **Boring picture prompt** | the picture that gives you a good 3D model | [picture-prompt.md](references/picture-prompt.md) |
| **Map inspector** | finds a house on the road or a door to nowhere, before anything is built | [map_check.mjs](tools/map_check.mjs) |
| **Check list** | what to look for before you post | [look-at-your-work.md](references/look-at-your-work.md) |
| **A small winter street in 3D** | with a railway crossing, a red car and two people. Your place to start | [street/](street) |

It is a good start, not the whole machine behind our own films. Your first film will look simpler than the ones in the video.

## What you need

| | Why | Check that you have it |
|---|---|---|
| [Claude Code](https://claude.com/claude-code) | it does the work | `claude --version` |
| [Node](https://nodejs.org) 22 or newer | takes the pictures, checks the map | `node --version` |
| [Python](https://python.org) 3 with numpy | counts the cuts | `python --version` |
| [ffmpeg](https://ffmpeg.org) | turns pictures into a film | `ffmpeg -version` |
| Chrome (or Edge on Windows) | draws the 3D | you probably have it |
| A graphics card | makes it fast. Without one it works, but slowly | |

numpy comes with one line: `pip install numpy`

**Missing something?** Open Claude Code and say: *"Install Node 22, Python 3 with numpy, and ffmpeg on this computer, then check that they work."*

## Install

### The easy way: let Claude do it
Open Claude Code and paste this:
```
Install the skill from https://github.com/torquy7777/stickman-animation into my personal skills folder, as stickman-animation.
Then check that Node 22, Python with numpy, ffmpeg and Chrome are there, and tell me what is missing.
```

### With git
Mac, Linux, or Git Bash on Windows:
```
git clone https://github.com/torquy7777/stickman-animation ~/.claude/skills/stickman-animation
```
Windows PowerShell:
```
git clone https://github.com/torquy7777/stickman-animation "$HOME\.claude\skills\stickman-animation"
```

### Without git
1. Press the green **Code** button at the top of this page, then **Download ZIP**.
2. Unzip it and rename the folder from `stickman-animation-main` to `stickman-animation`.
3. Put it into your skills folder. If there is no `skills` folder yet, make one.
   - Mac and Linux: `~/.claude/skills/`
   - Windows: `C:\Users\YOUR NAME\.claude\skills\`

**Is it in the right place?** This file must exist: `.claude/skills/stickman-animation/SKILL.md`. If you see `stickman-animation/stickman-animation/SKILL.md`, move the inner folder up.

Then close Claude Code and open it again.

## First run

Start Claude Code in a new, empty folder and say:
```
Use the stickman-animation skill. Do the first run and show me the pictures.
```
Claude runs three small tests. This is what you should see:

| Test | Good answer |
|---|---|
| the cut counter tests itself | `SELF TEST OK` |
| the map inspector walks over the street | `MAP OK` |
| three pictures of the street | a page called `pictures/sheet.jpg` |

If all three work, you are ready. If not, look at [Help](#help).

## Make your first Short

Say this, with your own idea:
```
Use the stickman-animation skill. I want to make a Short, upright, about 60 seconds.
My idea: WHY MANHOLE COVERS ARE ROUND.
Ask me what you need to know, then go step by step and show me each step before the next one.
```
Claude then goes through seven steps. **You decide after every step.**

| | Claude does | You do |
|---|---|---|
| 1. Idea | finds ten ideas, each with a true fact and a link | pick one |
| 2. Script | writes about 230 words along the skeleton | read it aloud, change what sounds wrong |
| 3. Voice | cuts the pauses, writes down when every word starts | record it, or have it made by a voice service |
| 4. Boring pictures | builds each hard thing from a picture, compares, fixes | make the picture in any image tool |
| 5. The place | draws the map, checks it, builds the street | say what should stand where |
| 6. The camera | plans every swing and every cut | say where it is boring |
| 7. Eyes | takes pictures, finds faults, fixes the three worst | look too, and listen to the end |

![The story skeleton](docs/skeleton.jpg)

**The best thing you can say, again and again:** *"Take pictures, look at them, and tell me the three worst things. Then fix them."* Claude does not see the film until you make it look.

![A lamp post in front of a face](docs/look-at-it.jpg)

## Use only one tool

You don't have to make a whole film. Each tool works alone.

### Count the cuts in a film
> "Use the stickman-animation skill. Count the real cuts in film.mp4 and show me the page."

Or by hand, from the skill folder:
```
python tools/cut_counter.py film.mp4 --sheet
```
You get the number of cuts, the cuts per 10 seconds, and a page with the picture before and after every cut. Look at that page: when the whole picture goes black, it can count one too many.

We tested it on four of our own films, where we know every cut. It found 133 of 134.

![The cut counter is tested on a film with known cuts](docs/cut-counter.jpg)

### Get a good 3D model
Copy the prompt from [picture-prompt.md](references/picture-prompt.md) into your image tool and change the words in capitals. Then give Claude the picture and the second text from the same page.

![The boring picture prompt](docs/picture-prompt.jpg)

### Check a place before you build it
```
node tools/map_check.mjs street/map.js draw
```
It prints the street as letters and every fault it finds.

![The map inspector on the map](docs/map-inspector.jpg)

### Check a film before you post it
> "Use the stickman-animation skill. Go through the check list with film.mp4."

## Change the street

Nearly everything is in one file: [street/map.js](street/map.js). Just tell Claude what you want:

- "Make the car yellow and put a bakery on the corner."
- "Make it a summer morning: warm light, no snow, green trees."
- "Give the woman a red coat and short hair. She waves at second 3 and laughs at second 5."
- "Start behind the car, swing to the people, then cut to the railway crossing."

Good to know:
- The people have five moods (happy, shock, sad, laugh, angry) and six hand poses (rest, wave, cheeks, point, hips, up).
- Clothes, hair, eyes and size are one line each in `street/map.js`.
- New houses go at the end of the list.
- After every change, the map inspector must say `MAP OK` again.

## Make the film

> "Make two seconds first, from 3 to 5, and tell me how long the whole film will take."

By hand, a Short with your voice:
```
node tools/pictures.mjs street --film film.mp4 --w 1080 --h 1920 --sound voice.wav
```

| Option | What it does |
|---|---|
| `--w 1080 --h 1920` | upright, for a Short. Leave it out for a wide film |
| `--from 3 --to 5` | only this part |
| `--sound voice.wav` | puts your sound under the film |
| `--fps 30` | pictures per second |

One minute is about 1,800 pictures. If your computer is slow, make a small film first (`--w 540 --h 960`), or rent a computer with a graphics card by the hour.

## Help

| What you see | What to do |
|---|---|
| Claude does not know the skill | Look at the place of `SKILL.md` ([Install](#install)), then close Claude Code and open it again. |
| `This needs Node 22 or newer` | Install the newest Node from [nodejs.org](https://nodejs.org), then open a new window. |
| `python` is not found | Write `python3`. |
| `No module named numpy` | `pip install numpy` (or `python3 -m pip install numpy`) |
| `ffmpeg` is not found | Install ffmpeg and open a new window. |
| `I cannot find Chrome` | Install Chrome, or say where it is: `CHROME=/path/to/chrome` |
| `No real graphics card found` | It still works, but it is very slow. Make small, short films, or rent a computer with a graphics card. |
| The page was not ready | The street loads three.js from the internet. Check your connection and try again. |
| A long list from the map inspector | That is its job. Say: "Fix the map until it says MAP OK." |
| A face or a thing looks wrong | Say: "Take a big picture of it, tell me what is wrong, and fix it." |

Still stuck? Copy the whole red text into Claude and say: *"Fix this."* If that does not help, [write to us here](https://github.com/torquy7777/stickman-animation/issues) with the text, and say if you use Windows, Mac or Linux.

## Questions

**Does it cost money?**
The skill is free. You need your own access to Claude Code, and voice or image services may cost something.

**May I earn money with my films?**
Yes. You may use and change everything in here, also for videos that earn money. It comes without any guarantee.

**Is a voice included?**
No. Record your own, or use a voice service. Only use voices, music and sounds that you may use.

**Can I copy a big channel with it?**
Learn the rhythm from big channels, not their characters, pictures, music or stories. YouTube can take the ad money from a whole channel for [copying without real changes](https://support.google.com/youtube/answer/1311392).

**Is this from Anthropic, Ricks Clips or Segment Zero?**
No. This skill is not connected to any of them.

**How do I get a newer version?**
With git: `git -C ~/.claude/skills/stickman-animation pull`. Without git: download it again.

---

[![It is all code](docs/its-all-code.jpg)](https://www.youtube.com/watch?v=WcXpPfQ3msc)

Made by [Thread Tales](https://www.youtube.com/channel/UCkIBBXFA-XkI_cB5iSG8qfg). If the skill helps you, show us your first film in the comments of [the video](https://www.youtube.com/watch?v=WcXpPfQ3msc).

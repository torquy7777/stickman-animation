# Look at your work

Claude writes the code, but it does not see the film. Not until you make it look. Do this after every change, and again on the finished film.

## 1. Take pictures and put them on one page
```
node tools/pictures.mjs street 1,3,5,7,9,11
```
For a Short add `--w 1080 --h 1920`. Take pictures in the shape you will post.

Open the page `pictures/sheet.jpg`. Then open two or three of the pictures in full size: small pictures hide small faults.

## 2. Go looking for trouble
Go through this list for every picture. Write down what you SEE, not what the code should do.

**In the way**
- [ ] A post, a tree or a wall between the camera and the person
- [ ] A hand or a hat over a face
- [ ] Words over a face, or cut off at the edge
- [ ] The camera inside a house, or under the ground

**Broken**
- [ ] Something floats, or sinks into the floor
- [ ] Two things go through each other
- [ ] A face is grey, black or missing
- [ ] A house without a back, a road that stops, an empty side

**Hard to understand**
- [ ] Cover the words. Can you still say what happens?
- [ ] Is the important thing big enough? On a phone it is as small as your thumb.
- [ ] Do you know where to look in the first half second?
- [ ] Is the picture as dark or as bright as the story?

**In motion** (look at 6 pictures from one second)
- [ ] Does the camera rest, so that people can act?
- [ ] Does anything jump for one picture?
- [ ] Does something new show up every second or two?

## 3. Fix, and look again
Fix the three worst faults, take the same pictures again, and compare. Stop when a whole round finds nothing big.

## 4. Before you post
- [ ] `python tools/cut_counter.py film.mp4 --sheet` : about 2 cuts every 10 seconds, and every cut goes to a new place
- [ ] The fact is true, and you have the link
- [ ] No music, clip or character that is not yours to use
- [ ] The sound at the start is not louder than the rest
- [ ] Watch it on a phone, without sound: is it clear?
- [ ] **You** listen to it with headphones, all the way to the end. Claude can measure a sound, but it cannot hear it. A voice can have perfect numbers and still sound like an empty swimming pool.

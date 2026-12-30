# The boring picture

A pretty picture gives you a bad 3D model. It shows one side, in nice light, with half of the thing hidden. We gave Claude one beautiful picture of a truck on an icy road, and got a fridge with wheels.

A boring picture gives you a good model: one thing, empty background, three sides.

## The prompt (change the words in capitals)
```
Model sheet of ONE THING: a RED 1960s TANK TRUCK WITH A SHINY STEEL TANK.
Plain light grey studio background. Nothing else in the picture: no people, no road, no words, no logo.
The same THING three times, same size, same colours, same details:
1. straight from the side
2. straight from the front
3. from the front corner, a little from above
Soft even light, no strong shadows. Every part can be seen: WHEELS, STEPS, LAMPS, PIPES, HANDLES.
Clean stylised 3D cartoon look, rounded edges, real proportions.
```

## Before you build
- Is it really the same thing three times? If the doors move from picture to picture, make a new one.
- Is something hidden? Ask for one more picture from behind.
- Do not use a brand, a famous character, or a real person.

## Then say this to Claude
```
Look at the picture. Write down a list first: every part you see, how long, wide and high it is compared
with one wheel, and its colour. Then build it in three.js, one part at a time, with rounded shapes, no plain boxes.
Take a picture from the same three sides and put it next to mine. Tell me the three biggest differences.
Fix them, and take the pictures again. Do this at least twice.
```
The last three lines matter most. Without them Claude never sees what it made.

## Places
For a street or a room, make one picture of the mood (light, weather, colours) and boring pictures of the things in it. The place itself comes from the map, not from the picture.

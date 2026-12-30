// map.js: the plan of the street, the people, the car, the light and the camera. Nearly everything you want to change is in this file.
// After every change run:  node tools/map_check.mjs street/map.js draw
// Numbers are metres. x = along the street (+x = east), z = across it (-z = north, +z = south). In the drawn plan north is at the top.
export const map = {
  name: 'Lantern Street', size: 70,
  roads: [
    { id: 'main', pts: [[-90, 0], [90, 0]], w: 6.4, walk: 1.8 },
    { id: 'hill', pts: [[-16, 0], [-18, -20], [-26, -46], [-30, -90]], w: 4.4, walk: 1.0 },
    { id: 'farm', pts: [[27, 0], [29, 24], [24, 50], [26, 90]], w: 4.0, walk: .8 },
  ],
  rail: { x: 9, w: 3.2 },                                              // the railway crosses the main street here, from north to south
  // add new houses at the END of the list (the place in the list decides between brick and wood)
  // f = where the front door looks: 's' (to +z), 'n' (to -z), 'e' (to +x), 'w' (to -x)
  houses: [
    { x: -37, z: -9.6, w: 7, d: 6, h: 5.4, f: 's', col: '#c4614a', roof: '#5b4a58' }, { x: -27, z: -9.4, w: 6.4, d: 6, h: 3.4, f: 's', col: '#e0b45c', roof: '#8a4636' },
    { x: -7.6, z: -9.6, w: 6.8, d: 6, h: 5.2, f: 's', col: '#5f93a0', roof: '#5b4a58' }, { x: 1, z: -9.4, w: 6, d: 5.8, h: 3.4, f: 's', col: '#d98562', roof: '#7a3e34' },
    { x: 17.4, z: -9.6, w: 6.8, d: 6, h: 5.4, f: 's', col: '#e8dcc0', roof: '#8a4636' }, { x: 26, z: -9.4, w: 6.2, d: 6, h: 3.4, f: 's', col: '#b5533f', roof: '#5b4a58' }, { x: 35, z: -9.6, w: 6.8, d: 6, h: 5.2, f: 's', col: '#7f9f74', roof: '#7a3e34' }, { x: 45, z: -9.4, w: 6.8, d: 6, h: 3.4, f: 's', col: '#e0b45c', roof: '#5b4a58' },
    { x: -46, z: 9.6, w: 6.8, d: 6, h: 3.4, f: 'n', col: '#7f9f74', roof: '#8a4636' }, { x: -36, z: 9.6, w: 6.8, d: 6, h: 5.2, f: 'n', col: '#e8dcc0', roof: '#5b4a58' }, { x: -25, z: 9.4, w: 6.4, d: 6, h: 3.4, f: 'n', col: '#b5533f', roof: '#7a3e34' }, { x: -14, z: 9.6, w: 6.8, d: 6, h: 5.4, f: 'n', col: '#e0b45c', roof: '#5b4a58' },
    { x: 18, z: 9.6, w: 6.4, d: 6, h: 3.4, f: 'n', col: '#5f93a0', roof: '#8a4636' }, { x: 38, z: 9.6, w: 6.8, d: 6, h: 5.2, f: 'n', col: '#c4614a', roof: '#5b4a58' }, { x: 48, z: 9.4, w: 6.4, d: 6, h: 3.4, f: 'n', col: '#e8dcc0', roof: '#7a3e34' },
    { x: -10.4, z: -23, w: 6, d: 6, h: 3.4, f: 'w', col: '#c4614a', roof: '#5b4a58' }, { x: -29, z: -27, w: 6, d: 6, h: 5.2, f: 'e', col: '#e8dcc0', roof: '#8a4636' }, { x: 37, z: 25, w: 6, d: 6, h: 3.4, f: 'w', col: '#7f9f74', roof: '#7a3e34' }, { x: 20, z: 30, w: 6, d: 6, h: 5.2, f: 'e', col: '#b5533f', roof: '#5b4a58' },
  ],
  // only lamps near the crossing (x between -24 and 28) really light up the street, the others only glow: every real light makes the film slower
  lamps: [[-31, -4.4], [-11.5, 4.4], [-3, -4.4], [13.6, 4.4], [21.6, -4.4], [32.5, 4.4], [40, -4.4], [-41, 4.4]],
  trees: [[-41.6, -5.4], [-22, -7.4], [-12.4, -6], [-3.2, -14], [5.4, -13.6], [13.2, -13], [21.8, -14.4], [30.6, -13.2], [40, -5.6], [-41, 13.4], [-30.6, 7], [-19.6, 13], [-8.4, 8], [-6, 15], [-.6, 12.6], [2.6, 17], [14, 15], [23, 8], [33.4, 7], [43, 14], [-16.6, -36], [-12, -32], [31, 36], [18, 42], [-36, -20], [-34, -36], [14.4, -24], [22, -24], [4, -26], [-2, -22], [30, -22], [40, -20], [-44, -20], [-26, 22], [-36, 20], [-16, 24], [2, 28], [-8, 30], [44, 24], [48, 34]],
  things: [{ id: 'bench', x: -9.2, z: 4.9 }, { id: 'mailbox', x: 4.4, z: -4.6 }, { id: 'snowman', x: -3.6, z: 7.6 }, { id: 'sled', x: -1.6, z: 7 }, { id: 'woodpile', x: 5.4, z: -9.4 }, { id: 'bike', x: 14.2, z: -5.6 }],
  // small things along the whole main road, one about every so many metres. ids: tub crates cans barrel shovel sacks basket.   keep = [x, z, radius] stays empty, for the people
  fill: { every: 3.4, list: ['tub', 'crates', 'shovel', 'barrel', 'tub', 'cans', 'sacks', 'basket'] }, keep: [[3, 5, 2.4]],
  fences: [[-9.4, 6.7, 1.3, 6.7], [3.4, 6.7, 6.6, 6.7], [11.6, 6.7, 14.2, 6.7], [-3.9, -7.2, -2.2, -7.2], [21, -7.2, 22.6, -7.2]],      // low garden fences: [x, z, x, z]
  strings: [[[-7.6, 4.7, -6.3], [-12.5, 4.7, 6.3]], [[17.4, 4.7, -6.3], [17.8, 3.5, 6.3]], [[35, 4.6, -6.3], [38, 4.6, 6.3]], [[-37, 4.6, -6.3], [-36, 4.6, 6.3]]],      // lights hung across the street, from [x, y, z] to [x, y, z]
  car: { x: 9, z: 1.5, col: '#d2202c' },
  // look = the point they look at. They turn towards it, but never so far that the camera loses the face
  // mood = 'happy', 'shock', 'sad', 'laugh', 'angry'.  hands = 'rest', 'wave', 'cheeks', 'point', 'hips', 'up'.  A list changes them at a second: [[0, 'happy'], [4, 'shock']]
  // hat = a colour or null.  style (hair) = 'short', 'long', 'bun'.  size: 1 = a grown-up, .72 = a child.  More options (boots, gloves, eyes, skin): street/people.js
  people: [
    { x: 3.6, z: 4.35, coat: '#2f8088', hat: '#e8b04a', scarf: '#d8552f', hair: '#8a4a2a', eyes: '#3f6a3a', look: [9, 1.5], mood: [[0, 'happy'], [3, 'shock']], hands: [[0, 'rest'], [5, 'point']] },
    { x: 2.45, z: 4.75, coat: '#8a4a8f', scarf: '#ffd05a', hair: '#c8772e', style: 'long', eyes: '#2f5f8f', look: [9, 1.5], mood: [[0, 'happy'], [4, 'shock']], hands: [[0, 'rest'], [6.5, 'cheeks']] },
  ],
  // the light: sun = the big light from the side, skyLight / groundLight = the soft light from above and below, fog = the colour far away, bright = everything, shine = how much the wet road mirrors the sky
  light: { sun: '#b4c4ff', sunPower: 1.7, skyLight: '#5f78d8', groundLight: '#2c274e', softPower: .42, fog: '#2f3e76', skyTop: '#121a3c', skyMiddle: '#3d4c8a', skyLow: '#c47e8a', bright: .95, shine: .42 },
  seconds: 12,
  // the camera: [second, camera x y z, look at x y z]. It moves smoothly from line to line.
  // To CUT (jump to a new place), write 'cut' at the end of the line it jumps to:  [10, -20, 2, 8, -14, 2, -9, 'cut']
  camera: [[0, -8.2, 4.4, 4.4, 5, 1.5, -1.4], [9, 4.2, 1.75, 10.4, 5.6, 1.25, 0]],
  cameraTall: [[0, -5.6, 4.4, 5.6, 6.2, 1.4, 1.2], [9, .5, 1.5, 10.6, 5.7, 1.95, 1.5]],       // the same for an upright film (a Short)
  lens: 40, lensTall: 56,                                             // how wide the camera sees, in degrees from top to bottom. Smaller = closer
};

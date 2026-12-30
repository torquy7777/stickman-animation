"""cut_counter.py: counts the REAL cuts in a video. A camera that swings very fast is not a cut.

  python tools/cut_counter.py film.mp4                 cuts, cuts per 10 seconds, how long one camera run lasts
  python tools/cut_counter.py film.mp4 --sheet         also saves a page with the picture before and after every cut: LOOK at it
  python tools/cut_counter.py film.mp4 --known 3.1,5.5,7.4     test it on a film where you know the cuts
  python tools/cut_counter.py --selftest               makes a small test film with known cuts and fast swings, and checks itself

Needs Python 3 with numpy, and ffmpeg.

How it works. A simple counter only asks: did the picture change a lot? In a fast swing the answer is yes on every picture, so it counts one swing as ten cuts.
This one slides each picture over the one before it and asks four things:
  1. does the new picture still fit on the old one somewhere?      (a swing: yes. a cut: no)
  2. did the colours jump at the same moment?                      (a new place has other colours)
  3. was it calmer just before and just after?                     (a swing lasts many pictures, a cut takes exactly one)
  4. are the SHAPES gone for good, half a second later too?        (a flickering lamp or a post that flies past: they come back)
It can still be fooled when the whole picture goes black. So use --sheet and look at the cuts it found.
"""
import json, os, subprocess, sys, tempfile
import numpy as np

def read(film, size=48):
    """the film as very small pictures, at most 30 a second, without the lower part (captions change all the time)"""
    q = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,avg_frame_rate', '-of', 'json', film], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if q.returncode: sys.exit('I cannot read this film: ' + film + '\n' + q.stderr)
    s = json.loads(q.stdout)['streams'][0]; a, b = map(float, s['avg_frame_rate'].split('/')); fps = min(30.0, a / b if b else 30.0); w, h = s['width'], s['height']
    W, H = (size, round(size * h / w)) if w <= h else (round(size * w / h), size); keep = round(H * (.65 if w <= h else .80))
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', film, '-an', '-vf', f'fps={fps:.5f},scale={W}:{H}:flags=area,format=rgb24', '-f', 'rawvideo', '-'], capture_output=True, stdin=subprocess.DEVNULL).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)[:, :keep].astype(np.float32), fps

def colour_jump(P):
    """0 = the same colours, 1 = nothing in common (every colour is shared between neighbouring boxes, so a small change of light is not a jump)"""
    n = len(P); v = P.reshape(n, -1, 3) / 256 * 6 - .5; f = np.floor(v); u = v - f; f = f.astype(int); H = np.zeros((n, 512), np.float32); row = np.arange(n)[:, None]
    for c in range(8):
        d = np.array([c >> 2 & 1, c >> 1 & 1, c & 1]); k = np.clip(f + d + 1, 0, 7); wt = np.prod(np.where(d, u, 1 - u), axis=2)
        np.add.at(H, (np.broadcast_to(row, wt.shape), k[..., 0] * 64 + k[..., 1] * 8 + k[..., 2]), wt)
    H = np.sqrt(H / H.sum(1, keepdims=True)); return 1 - (H[1:] * H[:-1]).sum(1)

def best_fit(G):
    """slides every picture over the one before it, all ways that keep 45 % of it: 1 = fits perfectly somewhere, 0 = fits nowhere"""
    n, h, w = G.shape; S = (2 * h, 2 * w); one = np.fft.rfft2(np.ones((h, w)), S); area = np.fft.irfft2(one * np.conj(one), S); ok = area > .45 * h * w; out = np.ones(n - 1)
    for i in range(0, n - 1, 64):
        A, B = G[i:i + 64], G[i + 1:i + 65]; A = A[:len(B)]; A = A - A.mean((1, 2), keepdims=True); B = B - B.mean((1, 2), keepdims=True)
        c = np.fft.irfft2(np.fft.rfft2(A, S) * np.conj(np.fft.rfft2(B, S)), S); ea = np.fft.irfft2(np.fft.rfft2(A * A, S) * np.conj(one), S); eb = np.fft.irfft2(one * np.conj(np.fft.rfft2(B * B, S)), S)
        out[i:i + len(B)] = np.where(ok, c / np.sqrt(np.maximum(ea * eb, h * w)), -1).max((1, 2))
    return out

def shapes(G):
    """only the shapes: every spot is compared with the spots around it, so light and dark do not matter"""
    L = np.log(G.astype(np.float64) + 6)
    def box(X, r=3): p = np.pad(X, ((0, 0), (r + 1, r), (r + 1, r)), mode='edge').cumsum(1).cumsum(2); k = 2 * r + 1; return (p[:, k:, k:] - p[:, :-k, k:] - p[:, k:, :-k] + p[:, :-k, :-k]) / k ** 2
    m = box(L); return np.clip((L - m) / (np.sqrt(np.maximum(box(L * L) - m * m, 0)) + .06), -2.5, 2.5)

def count(film):
    P, fps = read(film); n = len(P); G = P.mean(3); jump, fit = colour_jump(P), best_fit(G); S = shapes(G); cuts = []; known = {}
    def same(a, b):                                                                          # do the shapes of picture a fit on picture b?
        a, b = max(0, a), min(n - 1, b)
        if (a, b) not in known: known[a, b] = float(best_fit(np.stack([S[a], S[b]]))[0])
        return known[a, b]
    for i in range(n - 1):
        near = [j for j in range(max(0, i - 4), min(n - 1, i + 5)) if abs(j - i) > 1]
        if not near or (cuts and i + 1 - cuts[-1] <= 3): continue
        j0, f0 = np.median(jump[near]), np.median(fit[near])
        if fit[i] > .82 or fit[i] > f0 - .10 or jump[i] < .008 or jump[i] < 4 * j0 + .004: continue              # questions 1, 2 and 3
        if same(i, i + 1) > np.median([same(j, j + 1) for j in near]) - .20: continue
        if max(same(i - a, i + 1 + b) for a in (0, 2, 5) for b in (0, 3, 7, 12, 17)) < .42: cuts.append(i + 1)      # question 4
    simple = int((np.abs(np.diff(G, axis=0)).mean((1, 2)) > 14).sum())                          # what a simple counter would say
    return dict(fps=fps, seconds=n / fps, cuts=[round(c / fps, 2) for c in cuts], simple=simple)

def report(film, r):
    T = [0] + r['cuts'] + [r['seconds']]; L = sorted(b - a for a, b in zip(T, T[1:]))
    print(f"{os.path.basename(film)}: {r['seconds']:.1f} seconds\nreal cuts: {len(r['cuts'])} = {len(r['cuts']) / r['seconds'] * 10:.1f} every 10 seconds   (a simple counter says {r['simple']})")
    print(f"one camera run: {L[len(L) // 2]:.1f} s in the middle, {L[-1]:.1f} s the longest\nat: {', '.join(f'{c:.2f}' for c in r['cuts']) or 'none'}")

def compare(found, known, tol=.12):
    left = list(found); hit = []
    for k in known:
        m = min(left, key=lambda c: abs(c - k), default=None)
        if m is not None and abs(m - k) <= tol: hit.append(k); left.remove(m)
    miss = [k for k in known if k not in hit]; print(f'known cuts {len(known)}: found {len(hit)}, missed {len(miss)} {miss}, false ones {len(left)} {left}'); return miss, left

def sheet(film, r):
    C = r['cuts'][:60]; out = os.path.splitext(film)[0] + '_cuts.jpg'
    if not C: return print('no cuts, no page')
    with tempfile.TemporaryDirectory() as D:
        for i, c in enumerate(C):
            for k, t in enumerate((c - 1.6 / r['fps'], c + .6 / r['fps'])): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{max(0, t):.3f}', '-i', film, '-frames:v', '1', '-vf', 'scale=-2:240', f'{D}/{i * 2 + k:03d}.png'], stdin=subprocess.DEVNULL)
        n = len(os.listdir(D)); cols = 10 if n > 4 else n; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{D}/%03d.png', '-vf', f'tile={cols}x{-(-n // cols)}:padding=6', '-frames:v', '1', out], stdin=subprocess.DEVNULL)
    print('page with every cut, before and after:', out)

def selftest():
    """five painted places, wide enough to swing through; the cuts are known because we make them"""
    rnd = np.random.default_rng(7); W, H, F = 180, 320, 30; places = []
    for p in range(5):
        A = np.ones((H, 900, 3), np.float32) * rnd.integers(60, 200, 3); A[H // 2:] = rnd.integers(40, 220, 3)
        for _ in range(90): x, y, a, b = rnd.integers(0, 860), rnd.integers(0, H - 30), rnd.integers(20, 90), rnd.integers(20, 120); A[y:y + b, x:x + a] = rnd.integers(0, 255, 3)
        places.append(A)
    plan = [(0, 2.0, [0, 0, 600, 600]), (1, 1.4, [300, 300, 300]), (2, 3.0, [640, 640, 60, 60, 500, 500]), (0, 1.2, [100, 140]), (3, 2.6, [0, 520, 520, 40]), (4, 1.0, [200, 200]), (1, 2.4, [700, 700, 0, 0])]   # place, seconds, where the camera stands: far apart = a swing
    raw = []; known = []; t = 0
    for p, s, K in plan:
        if t: known.append(round(t, 2))
        n = round(s * F); t += n / F; g = np.linspace(0, len(K) - 1, n + 1); X = np.array([K[min(int(u), len(K) - 2)] + (K[min(int(u), len(K) - 2) + 1] - K[min(int(u), len(K) - 2)]) * (lambda q: q * q * (3 - 2 * q))(u - min(int(u), len(K) - 2)) for u in g])
        for i in range(n): raw.append(np.mean([places[p][:, int(x):int(x) + W] for x in np.linspace(X[i], (X[i] + X[i + 1]) / 2, 6)], axis=0))      # with motion blur, like a real camera
    with tempfile.TemporaryDirectory() as D:
        f = os.path.join(D, 'selftest.mp4'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-pix_fmt', 'yuv420p', '-crf', '18', f], input=np.clip(np.stack(raw), 0, 255).astype(np.uint8).tobytes(), check=True)
        r = count(f); report(f, r); miss, false = compare(r['cuts'], known)
    print('SELF TEST OK' if not miss and not false else 'SELF TEST FAILED: do not trust the numbers'); return bool(miss or false)

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--selftest' in a: sys.exit(selftest())
    if not a or a[0].startswith('-'): sys.exit(__doc__)
    r = count(a[0]); report(a[0], r)
    if '--known' in a: compare(r['cuts'], [float(x) for x in a[a.index('--known') + 1].split(',')])
    if '--sheet' in a: sheet(a[0], r)

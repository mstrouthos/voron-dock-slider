"""Builds docs/model.js for the 3D assembly guide from geometry.npz (meshes exported from the CAD, mm, X left-right, Y front-back, Z up).
Run: uv run --python 3.12 --with numpy --with trimesh --with fast-simplification python build.py"""
import json, re, base64, hashlib, collections, numpy as np, fast_simplification
D = np.load('geometry.npz'); META = json.loads(str(D['meta'])); V, F = D['v'], D['f']
S, P = META['slide'], META['printer']
def mesh(i): return V[i['v'][0]:i['v'][1]].astype(float), F[i['f'][0]:i['f'][1]]
def box(x0, y0, z0, x1, y1, z1):
    v = np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float)
    return v, np.array([(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)])
def thin(v, f, n):
    u, inv = np.unique(v.round(3), axis=0, return_inverse=True); f = inv.ravel()[f]; f = f[(f[:,0] != f[:,1]) & (f[:,1] != f[:,2]) & (f[:,0] != f[:,2])]
    if len(f) > n: u, f = fast_simplification.simplify(u.astype(np.float32), f.astype(np.int32), target_reduction=1 - n / len(f))
    return u, f
GEO, KEY = [], {}
def geo(v, f):
    """Stores a mesh once; the same shape elsewhere only costs a position."""
    lo = v.min(0); q = v - lo; k = hashlib.md5((q.round(1) + 0.).tobytes() + f.astype(np.int32).tobytes()).hexdigest()
    if k not in KEY:
        e = np.maximum(q.max(0), 1e-6); KEY[k] = len(GEO); wide = len(v) > 65535
        GEO.append(dict(e=e.round(3).tolist(), v=base64.b64encode((q / e * 65535).round().astype('<u2').tobytes()).decode(), i=base64.b64encode(f.astype('<u4' if wide else '<u2').tobytes()).decode(), w=int(wide)))
    return KEY[k], lo.round(2).tolist()

# (name pattern, step, material, offset it flies in from: o = outboard, y, z). First match wins.
RULES = [
 (r'motor to hanger', 'hanger', 'steel', (-45, 0, 0)), (r'NEMA17', 'hanger', 'motor', (45, 0, 0)), (r'GT2 20T pulley', 'hanger', 'steel', (-28, 0, 0)),
 (r'^Hanger', 'hanger', 'print', (0, 0, 0)), (r'^Idler GT2', 'hanger', 'steel', (-42, 0, 0)), (r'^Washer', 'hanger', 'steel', (-36, 0, 0)), (r'^Idler bolt', 'hanger', 'steel', (-70, 0, 0)), (r'^Idler nut', 'hanger', 'steel', (0, 0, -30)),
 (r'Homing switch', 'hanger', 'switch', (-24, 0, 0)), (r'endstop switch', 'hanger', 'steel', (-50, 0, 0)), (r'V-wheel.*outboard', 'hanger', 'wheel', (-45, 0, 0)), (r'nut: outboard', 'hanger', 'steel', (-60, 0, 0)), (r'M5x25 SHCS: outboard', 'hanger', 'steel', (0, 0, -45)),
 (r'M5x30 SHCS: hanger', 'mount', 'steel', (0, 0, -50)), (r'T-nut.*hanger', 'mount', 'steel', (0, 0, -18)), (r'carriage to hanger', 'mount', 'steel', (45, 0, 0)), (r'^MGN9H', 'mount', 'rail', (-32, 0, 0)),
 (r'V-wheel.*inboard', 'beam', 'wheel', (-40, 0, 0)), (r'(M5x30 SHCS): inboard', 'beam', 'steel', (0, 0, -45)), (r'eccentric', 'beam', 'steel', (-55, 0, 0)), (r'large washer', 'beam', 'steel', (0, 0, 28)), (r'nyloc', 'beam', 'steel', (0, 0, 42)),
 (r'^Drawer beam', 'beam', 'alu', (0, -170, 0)), (r'^MGN9 rail 160', 'beam', 'rail', (0, -170, 0)), (r'MGN9 rail to beam', 'beam', 'steel', (0, -170, 0)),
 (r'^Side arm', 'arms', 'print', (0, -60, 0)), (r'side arm to beam', 'arms', 'steel', (0, -110, 0)), (r'side arm to dock', 'arms', 'steel', (50, 0, 0)), (r'^Dock rail', 'arms', 'alu', (0, -60, -60)),
 (r'^Lift mast', 'arms', 'print', (0, -60, 0)), (r'lift mast to beam', 'arms', 'steel', (0, -110, 0)), (r'lift idler axle', 'arms', 'steel', (-50, 0, 0)), (r'lift idler', 'arms', 'steel', (0, 0, 40)), (r'^MGN9 rail 100', 'arms', 'rail', (0, -90, 0)), (r'insert.*lift rail', 'arms', 'steel', (0, -75, 0)), (r'lift rail to mast', 'arms', 'steel', (0, -125, 0)),
 (r'^MGN9C', 'arms', 'rail', (0, -120, 0)), (r'^Lift shuttle MGN', 'arms', 'print', (0, -150, 0)), (r'^Lift shuttle', 'arms', 'print', (0, 0, 130)), (r'shuttle to carriage', 'arms', 'steel', (0, -180, 0)), (r'shuttle to rail top', 'arms', 'steel', (0, 0, 60)), (r'shuttle to rail front', 'arms', 'steel', (0, -90, 0)),
 (r'^Belt end block', 'ends', 'print', (0, 50, 0)), (r'end block to beam', 'ends', 'steel', (0, 95, 0)), (r'^Tensioner', 'ends', 'print2', (-40, 0, 0)), (r'nut: belt tensioner', 'ends', 'steel', (-60, 0, 0)), (r'belt tensioner', 'ends', 'steel', (0, 70, 0)),
 (r'belt loop|belt end', 'belt', 'belt', (0, 0, -25)), (r'^Lift belt anchor', 'lift', 'print', (0, 0, 55)), (r'lift anchor', 'lift', 'steel', (0, 0, 90)), (r'lift belt gate', 'lift', 'steel', (0, 0, 110)),
 (r'Short door', 'box', 'door', (0, -90, 0)), (r'panel side', 'box', 'panel', (90, 0, 0)), (r'panel top|foam.*top', 'box', 'panel', (0, 0, 90)), (r'panel bottom|foam.*bottom', 'box', 'panel', (0, 0, -90)), (r'panel front|foam.*front', 'box', 'panel', (0, -170, 0)), (r'foam', 'box', 'dark', (90, 0, 0)), (r'^Box clip', 'box', 'print2', (0, -190, 0)), (r'^Box|^Door header', 'box', 'alu', (0, -90, 0)), (r'box|door header', 'box', 'steel', (0, -130, 0)),
]
COMP = {'Front slide (fixed)': 0, 'Front slide (moving row)': 1, 'Front slide V-wheel (fixed)': 0, 'Front slide V-wheel (moving row)': 1, 'Front slide belt lift (drawer)': 1, 'Front slide belt lift (lifted row)': 2, 'Front slide belt lift (belt anchors, fixed)': 0,
        'Front slide MGN lift (drawer)': 1, 'Front slide MGN lift (lifted row)': 2, 'Front slide MGN lift (belt anchors, fixed)': 0, 'Front slide MGN lift (hangers, fixed)': 0}
VER = {'rails': ['Front slide (fixed)', 'Front slide (moving row)'], 'wheels': ['Front slide V-wheel (fixed)', 'Front slide V-wheel (moving row)'],
       'rails-lift': [c for c in COMP if 'MGN lift' in c], 'wheels-lift': ['Front slide V-wheel (fixed)'] + [c for c in COMP if 'belt lift' in c]}
PRETTY = [(r'^HW ', ''), (r'( [LR])?( \(\d+\))?$', ''), (r' (ext|L ext|R ext)$', ''), (r' \(printed\)', ''), (r'^(MGN9H carriage).*', r'\1'), (r'^NEMA17.*', 'NEMA17 pancake motor'), (r'^GT2 20T pulley.*', 'GT2 20T pulley, 5 mm bore'), (r'^Idler GT2.*', 'GT2 20T idler, 6 mm belt'), (r'^GT2 20T idler.*', 'GT2 20T idler, 6 mm belt'), (r'^Washer M5.*', 'M5 washer'), (r'^Idler bolt.*', 'M5x25 BHCS: idler axle'), (r'^Idler nut.*', 'M5 nut: idler axle, in the pocket'), (r'^GT2 belt.*', 'GT2 6 mm belt'), (r'^Box clip.*', 'Panel clip, 6 mm'), (r'^Short door.*', 'Shortened door'), (r', lip 18', ''), (r' ext\b', ''), (r' #\d$', ''), (r'(ring 2020 x 370) .*', r'\1'), (r'^Hat panel side [LR]', 'Hat panel side'), (r'2020 inside corner bracket 20x20', '2020 corner bracket'), (r'M5 drop-in T-nut 2020', 'M5 T-nut'), (r'M3 drop-in T-nut 2020', 'M3 T-nut')]
def pretty(n):
    for _ in range(2):
        for a, b in PRETTY: n = re.sub(a, b, n)
    return n
MAT, OUT = ['print', 'print2', 'alu', 'steel', 'rail', 'wheel', 'motor', 'belt', 'switch', 'panel', 'door', 'dark', 'dock', 'hat'], {}
def add(L, v, f, name, mv=0, step=None, mat=None, off=None):
    if step is None:
        r = next((r for r in RULES if re.search(r[0], name)), None); assert r, name; _, step, mat, off = r
    c = (v.min(0)[0] + v.max(0)[0]) / 2; g, p = geo(v, f); s = -1 if c < -195 else 1
    L.append([g, p, MAT.index(mat), step, pretty(name), mv, [off[0] * s, off[1], off[2]]])
for ver, comps in VER.items():
    L = []; lift = 'lift' in ver
    for i in S:
        n = i['name']; c = i['comp']
        if c in comps:
            if re.match(r'HW .*: dock \d', n): continue
            if n == 'Drawer beam 2020 V-slot x 167.5 L' and any(q[4].startswith('Drawer beam') and q[1][0] < -300 for q in L): continue
            v, f = mesh(i)
            if 'carriage' in n and '#' in n: v, f = thin(v, f, 500)
            elif re.search('V-wheel|Idler GT2|idler, lip|NEMA|pulley', n): v, f = thin(v, f, 700)
            else: v, f = thin(v, f, 4000 if '(printed)' in n else 320)
            add(L, v, f, n, COMP[c])
        elif c.startswith('Front box'):
            ext = ' ext' in n; z = i['z']
            top = n.startswith('Box panel top') or n.startswith('HW foam tape 3x6: top') or n.startswith('Box clip 1 ext') or bool(re.match(r'Box clip 1[123] ', n))
            if n.startswith('Box panel front') or (n.startswith('HW foam') and 'front' in n): continue
            if not lift and ext and not top: continue
            if lift and not ext and (n == 'Box front 2020 x 370 top' or (n.startswith('HW M5x16 BHCS: box blind joint') and -40 < z < -20 and np.ptp(V[i['v'][0]:i['v'][1], 0]) > np.ptp(V[i['v'][0]:i['v'][1], 1]))): continue
            v, f = thin(*mesh(i), 160 if 'door' in n else 240)
            if not lift and top: v = v - [0, 0, 150]
            add(L, v, f, n)
    for x in (-372.1, -17.9): add(L, *box(x - 2.9, 14.3, -94, x + 2.9, 20.8, -81.2), 'Homing switch, D2F-L')
    add(L, *box(-386.5, -97, -216.5, -3.5, -94, 116.5 if lift else -33.5), 'Box panel front 383 x %d' % (333 if lift else 183))
    if lift:
        for i in P:
            if i['comp'].startswith('Top hat'):
                n = i['name']; v, f = thin(*mesh(i), 260); add(L, v, f, n if re.search('panel|ring|upright|extension', n) else 'Hat panel clip', 0, 'prep', 'panel' if 'anel' in n else 'alu' if '2020' in n else 'dark', (0, 0, 120))
        add(L, *box(-386.5, 403, -26.5, -3.5, 406, 116.5), 'Hat panel rear 383 x 143', 0, 'prep', 'panel', (0, 0, 120))
    for k in range(5):                              # stand-ins for the tool docks: not part of this project
        x = -305 + 55 * k; m = 2 if lift else 1
        add(L, *box(x - 22, 2, -150, x + 22, 11, -91), 'Your tool dock (stand-in block)', m, 'dock', 'dock', (0, -80, 0))
        if k: add(L, *box(x - 14, 14, -190, x + 14, 40, -105), 'Your tool (stand-in block)', m, 'dock', 'dock', (0, 80, 0))
    OUT[ver] = L
PR = collections.defaultdict(list)
for i in P:
    q = i['path']; c = i['comp']; a = i['app']
    if c.startswith('Top hat') or re.search('Chain|Wago|Endstop|Hardware', q): continue
    k = 'panel' if c == 'Panels' and 'Transparent' in q else 'back' if c == 'Panels' else 'skirt' if c == 'Skirt' else 'alu' if 'xtrusion' in q else 'red' if 'Red' in a or 'Accent' in a else 'metal' if re.search('Alum|Stain|Screw|Brass|203,154|181,169', a) and 'Black' not in a else 'dark'
    v, f = thin(*mesh(i), {'skirt': 420, 'alu': 260, 'panel': 60, 'back': 200}.get(k, 330)); 
    if c == 'Panels' and v[:, 2].min() > 100: v = v - [0, 0, 150] ; k = 'top'
    PR[k].append((v, f))
PR['bed'].append(box(-320, 60, -216, -70, 310, -208)); PR['fronttop'].append(box(-380, -10, -40, -10, 10, -20))
CTX = {}
for k, L in PR.items():
    n = 0; vs, fs = [], []
    for v, f in L: vs.append(v); fs.append(f + n); n += len(v)
    v, f = np.vstack(vs), np.vstack(fs); CTX[k] = geo(v, f); print('printer', k, len(f))
open('../docs/model.js', 'w').write('window.MODEL=' + json.dumps(dict(geo=GEO, mat=MAT, parts=OUT, printer=CTX), separators=(',', ':')) + ';\n')
print(len(GEO), 'shapes')
for v, L in OUT.items():
    print('==', v, len(L)); c = collections.Counter((p[3], p[4]) for p in L)
    for (s, n), k in sorted(c.items()): print('  ', s, k, n)

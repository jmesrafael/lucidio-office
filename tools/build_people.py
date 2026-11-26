# Scale the cut sprites for the game (3x canvas) and write assets/art/people/people.js
import json
from PIL import Image
D = 'assets/art/people'; OUT = D + '/game'
import os; os.makedirs(OUT, exist_ok=True)
STAND_H = 117            # standing height in 3x pixels (= 34 game px)
# which cell is which pose (front frames face lower-right, back frames face upper-right, r1 sit frames face upper-left)
CAST = {
  't1':  {'row':1, 'front':['c4','c5','c4','c5'], 'back':['c7','c6','c8','c9'], 'sit':['c1','c2'], 'sitMirror':1},
  't2':  {'row':2, 'front':['c1','c2','c3','c4'], 'back':['c6','c7','c8'], 'torso':'c6'},
  't3':  {'row':3, 'front':['c1','c2','c3','c4'], 'back':['c6','c7','c8'], 'torso':'c6'},
  'acct':{'row':4, 'front':['c1','c2','c3','c4'], 'back':['c7','c8'], 'torso':'c7'},
  'it':  {'row':5, 'front':['c1','c2','c3','c4'], 'back':['c7','c8'], 'torso':'c7'},
}
ref = Image.open(f'{D}/r3c1.png'); k = STAND_H / ref.size[1]
def scaled(name, crop=None):
    im = Image.open(f'{D}/{name}.png')
    if crop: im = im.crop((0, 0, im.size[0], int(im.size[1]*crop)))
    w, h = max(1, round(im.size[0]*k)), max(1, round(im.size[1]*k))
    return im.resize((w, h), Image.LANCZOS)
man = {}
for pid, c in CAST.items():
    r = c['row']; e = {}
    for pose in ('front', 'back', 'sit'):
        if pose not in c: continue
        e[pose] = []
        for cell in c[pose]:
            fn = f'{pid}-{pose}-{cell}.png'; scaled(f'r{r}{cell}').save(f'{OUT}/{fn}'); e[pose].append(fn)
    if 'torso' in c:                       # upper body only, sits behind the chair back
        fn = f'{pid}-torso.png'; scaled(f'r{r}{c["torso"]}', .6).save(f'{OUT}/{fn}'); e['torso'] = fn
    e['sitMirror'] = c.get('sitMirror', 0); man[pid] = e
open(f'{D}/people.js', 'w').write('window.PEOPLE_SPRITES = ' + json.dumps(man) + ';\n')
print('scale', round(k, 3), 'files', len(os.listdir(OUT)))

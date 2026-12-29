"""Copies puzzle images from the workspace's images folder into docs/img, with thumbnails. Needs Pillow.
Run: python import_images.py ../images     (only when there are new puzzle images)"""
import csv, json, pathlib, re, shutil, sys
from PIL import Image
S = pathlib.Path(sys.argv[1]); R = pathlib.Path(__file__).resolve().parent; O = R/'docs/img'; (O/'thumb').mkdir(parents=True, exist_ok=True)
MAIN = {1: 'page1/original/p1_IMG_2821_b.webp', 2: 'page2/original/p2_F4EB010E_1968x2560.webp', 3: 'page3/original/p3_25159EC4_1976x2560.webp', 4: 'page4/original/p4_IMG_4818.jpg'}
KIND = {'Levels adjusted': 'levels', 'Crops': 'crop'}
def name(f):
    n = re.sub(r'^p\d_', '', pathlib.Path(f).stem); n = re.sub(r'_x\d$', '', n)
    for a, b in (('IMG_4236_levels_a', 'Whole page, version A'), ('IMG_4236_levels_b', 'Whole page, version B'), ('full-page_levels-adjusted', 'Whole page'), ('_levels-adjusted', ''), ('fromdoc_equalized', 'Whole page, contrast evened out'),
                 ('fromdoc_light_238-255', 'Whole page, lightest tones'), ('4818_light_244-255', 'Whole page, lightest tones'), ('fromdoc_dark_0-12', 'Whole page, darkest tones'), ('color_remapping_04', 'Whole page, colours remapped'),
                 ('step4-rings_crop_levels-annotated', 'Step 4 rings over the page 2 clock (solver overlay)'), ('_crop_annotated', ', marked up by solvers'), ('_crop', ''), ('arc_', 'number strings, '), ('glyphs_line', 'glyphs, line ')): n = n.replace(a, b)
    n = n.replace('_', ' ').replace('-', ' ').strip().replace('step4', 'Step 4'); return n[0].upper()+n[1:]
todo = [(n, 'main', f, f'Page {n}') for n, f in MAIN.items()]
for r in csv.DictReader(open(R.parent/'dashboard/images.csv', encoding='utf-8')):
    if re.match(r'Page \d', r['page']) and r['kind'] in KIND and int(r['kb']) >= 30: todo.append((int(r['page'][5]), KIND[r['kind']], r['file'], name(r['file'])))
out = []
for n, k, f, t in todo:
    b = pathlib.Path(f).name; shutil.copyfile(S/f, O/b); im = Image.open(S/f).convert('RGB'); w, h = im.size
    im.thumbnail((1100, 1500) if k == 'main' else (640, 800)); th = 'thumb/'+pathlib.Path(b).stem+'.webp'; im.save(O/th, quality=84)
    out.append(dict(page=n, kind=k, file=b, name=t, thumb=th, w=w, h=h, tw=im.width, th=im.height))
(R/'content/images.json').write_text(json.dumps(out, indent=1), encoding='utf-8'); print(len(out), 'images')

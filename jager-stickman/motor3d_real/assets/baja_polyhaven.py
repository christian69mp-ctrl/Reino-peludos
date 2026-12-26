"""Descarga assets CC0 de Poly Haven (D-ESTUDIO-057) en assets/ph/. Uso: python3 assets/baja_polyhaven.py
Modelos glTF 1k (con sus texturas), texturas 1k (diff, nor_gl, rough) y HDRI 2k."""
import json, os, urllib.request
UA = {'User-Agent': 'jager-render/1.0'}
req = lambda u: urllib.request.Request(u, headers=UA)
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ph')
MODELOS = ['rock_face_01', 'rock_face_02', 'namaqualand_cliff_01', 'boulder_01',
           'stone_fire_pit', 'tree_stump_01', 'dead_tree_trunk', 'dry_branches_medium_01', 'wooden_bowl_01', 'rock_07', 'rock_09',
           # piloto M (tratamientos médicos): s. XVIII-XX
           'barrel_03', 'wine_barrel_01', 'wooden_crate_01', 'wooden_bucket_01', 'wooden_lantern_01', 'vintage_oil_lamp',
           'vintage_suitcase', 'fancy_picture_frame_01', 'mantel_clock_01', 'wooden_bookshelf_worn', 'painted_wooden_table',
           'wooden_candlestick', 'brass_pot_01', 'ceramic_pot', 'painted_wooden_chair_01', 'wooden_stool_01', 'metal_office_desk', 'modern_arm_chair_01']
TEXTURAS = ['snow_02', 'dark_rock', 'brown_leather', 'curly_teddy_natural', 'forest_ground_04', 'rock_face',
            'cobblestone_floor_04', 'red_brick_03', 'worn_planks', 'white_plaster_02', 'old_wood_floor', 'stone_wall_04', 'herringbone_parquet', 'grey_plaster']
HDRIS = ['horn-koppe_snow', 'misty_pines', 'cobblestone_street_night', 'fireplace']
def get(u, dest):
    if os.path.exists(dest): return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with urllib.request.urlopen(req(u), timeout=120) as r, open(dest, 'wb') as f: f.write(r.read())
def files(a):
    with urllib.request.urlopen(req(f'https://api.polyhaven.com/files/{a}'), timeout=60) as r: return json.load(r)
for m in MODELOS:
    try:
        g = files(m)['gltf']['1k']['gltf']; d = os.path.join(BASE, 'm', m)
        get(g['url'], os.path.join(d, os.path.basename(g['url'])))
        for rel, inc in g.get('include', {}).items(): get(inc['url'], os.path.join(d, rel))
        print('ok', m)
    except Exception as e: print('FALLA', m, e)
for t in TEXTURAS:
    try:
        f = files(t); d = os.path.join(BASE, 't', t)
        for k in ('Diffuse', 'nor_gl', 'Rough', 'arm'):
            if k in f and '1k' in f[k]: get(f[k]['1k']['jpg']['url'], os.path.join(d, f'{k}.jpg'))
        print('ok', t)
    except Exception as e: print('FALLA', t, e)
for h in HDRIS:
    try:
        u = files(h)['hdri']['2k']['hdr']['url']; get(u, os.path.join(BASE, 'hdri', h + '_2k.hdr')); print('ok', h)
    except Exception as e: print('FALLA', h, e)

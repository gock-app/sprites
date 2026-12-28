# Takes animals to a scene: copies the sheet of each, and puts its animal.json in the animals.json of the scene, in the
# place of the one it has, if any. Their places go as they are, and need to be drawn again for another landscape.
#   python install.py SCENE-FOLDER fox frog
import json, os, shutil, sys
from sheet import text
SHEETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'animals')
scene, asked = sys.argv[1], sys.argv[2:]; file = os.path.join(scene, 'animals.json')
data = json.load(open(file, encoding='utf-8')) if os.path.exists(file) else {'animals': []}
for id in asked:
    a = json.load(open(os.path.join(SHEETS, id, 'animal.json'), encoding='utf-8'))
    os.makedirs(os.path.join(scene, 'animals'), exist_ok=True); shutil.copyfile(os.path.join(SHEETS, id, id + '.png'), os.path.join(scene, 'animals', id + '.png'))
    at = next((i for i, b in enumerate(data['animals']) if b['id'] == id), None)
    if at is None: data['animals'].append(a)
    else: data['animals'][at] = a
    print(id)
open(file, 'w', encoding='utf-8', newline='\n').write(text(data) + '\n')

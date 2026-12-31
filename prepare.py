from pathlib import Path
import json, shutil, subprocess
base = Path(__file__).resolve().parent
subprocess.run(['git','apply',str(base/'kage.patch')],check=True)
root = Path('Telegram/Telegram-iOS')
icon = root/'JerkgramGlassReveal.icon'
metadata = icon/'icon.json'
data = json.loads(metadata.read_text())
data['fill'] = {'solid':'srgb:0.09804,0.09804,0.12549,1.00000'}
group = data['groups'][0]
group['layers'] = [{'name':'Kage','image-name':'Kage.png','glass':False}]
group['specular'] = False
group.pop('shadow',None)
group.pop('blur-material',None)
metadata.write_text(json.dumps(data))
shutil.copyfile(base/'Kage.png',icon/'Assets/Kage.png')
shutil.copyfile(base/'Kage.png',root/'JerkgramGlassUIPreviews/JerkgramGlassRevealPreview.png')
icon.rename(root/'KagePrimary.icon')
(root/'JerkgramGlassUIPreviews/JerkgramGlassRevealPreview.png').rename(root/'JerkgramGlassUIPreviews/KagePrimaryPreview.png')
for index in range(1,11):
    folder = f'Kage{index:02}.alticon'
    shutil.copytree(base/'icons'/folder,root/folder)

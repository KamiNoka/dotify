# Run with CairoSVG, Pillow, DejaVu Sans
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import cairosvg
out=Path(__file__).resolve().parent
art=[
('Eclipse','241340','0d0816','efaaff','7447ff','<path d="M77 20A37 37 0 1 0 83 75Q31 89 42 34Q49 14 77 20Z"/><path d="M64 25Q65 45 84 46Q65 48 64 67Q62 48 44 46Q62 45 64 25"/>'),
('Fold','e8fbff','9abfff','386efe','11307e','<path d="M12 42L89 14L68 85L43 60L29 74L30 53Z"/><path fill="#8ce6ff" d="M30 53L89 14L43 60L29 74Z"/><path fill="#fff" d="M89 14L43 60L50 67Z"/>'),
('Signal','071c29','0b101e','92fff1','00a4ec','<g stroke="url(#a)" stroke-width="8" stroke-linecap="round"><path d="M22 39V61M36 23V77M50 38V62M64 26V42M64 58V74M78 17V32M78 68V83"/></g>'),
('Bloom','330b33','721548','fff4e2','ff518e',''.join(f'<path transform="rotate({i*72} 50 50)" d="M49 44 Q23 27 43 12L50 18L57 12 Q77 27 51 44Z"/>' for i in range(5))+'<circle cx="50" cy="50" r="5" fill="#ffd783"/>'),
('Ink','fff9e9','ebd6b8','302831','0b080d','<circle cx="68" cy="30" r="17" fill="#fe4935"/><path d="M28 19L44 15L38 46L77 19L46 52L77 83L62 80L36 59L29 87L20 79Z"/>'),
('Portal','182943','0c0b1f','85efff','b46dff',''.join(f'<rect transform="rotate({i*14} 50 50)" x="{16+i*6}" y="{16+i*6}" width="{68-i*12}" height="{68-i*12}" rx="{16-i*2}" fill="none" stroke="url(#a)" stroke-width="4"/>' for i in range(5))),
('Orbit','fc8a39','ea3356','ffffff','ffe8b8','<circle cx="50" cy="50" r="23"/><ellipse cx="50" cy="50" rx="42" ry="11" transform="rotate(-33 50 50)" fill="none" stroke="#ff673d" stroke-width="8"/><ellipse cx="50" cy="50" rx="42" ry="11" transform="rotate(-33 50 50)" fill="none" stroke="white" stroke-width="4"/><circle cx="72" cy="17" r="4"/>'),
('Ghost','7b6afd','3525a3','ffffff','c3b8ff','<path d="M19 80V46A31 31 0 0 1 81 46V80Q80 85 75 82L65 74L53 83Q50 85 47 83L35 74L25 82Q20 86 19 80"/><g fill="#4430b2"><rect x="33" y="37" width="10" height="17" rx="5"/><rect x="57" y="37" width="10" height="17" rx="5"/></g>'),
('Rush','1e2827','080f14','deff65','45efac','<path d="M29 22H47L38 46L69 22H91L52 51L73 78H51L35 55L27 78H10Z"/><path d="M14 26H24L18 43H8Z" opacity=".5"/>'),
('Echo','252730','050609','fff','8e96ab','<path d="M15 46C15 7 85 7 85 46Q85 76 47 76L23 89L27 69Q15 62 15 46"/><path d="M29 46Q50 16 71 46Q50 76 29 46" fill="#17191f"/><circle cx="50" cy="46" r="8"/>')
]
art=[('G1',*art[0][1:]),('G2',*art[1][1:]),*[(art[i][0],'250709','030304','ff4932','be0014',art[i][-1]) for i in (0,1,3,5,6,8,9)],art[4]]
sheet=Image.new('RGB',(1100,830),'#14141c')
d=ImageDraw.Draw(sheet)
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
d.text((44,32),'KAGEGRAM   /   G3',font=font(35),fill='#f4eeff')
for i,(name,b,c,a,e,shape) in enumerate(art):
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 100 100"><defs><linearGradient id="a" x2="0%" y2="100%"><stop stop-color="#{a}"/><stop offset="1" stop-color="#{e}"/></linearGradient><linearGradient id="b" x2="40%" y2="100%"><stop stop-color="#{b}"/><stop offset="1" stop-color="#{c}"/></linearGradient></defs><rect width="100" height="100" fill="url(#b)"/><g fill="url(#a)">{shape}</g></svg>'
 path=out/f'Kage{i+1:02}.png'
 if i<2: path.write_bytes((out/f'G{i+1}.png').read_bytes())
 else: cairosvg.svg2png(bytestring=svg.encode(),write_to=str(path))
 im=Image.open(path).convert('RGB')
 if i>=2: im.save(path)
 x=44+i%5*207;y=120+i//5*275
 mask=Image.new('L',(164,164));ImageDraw.Draw(mask).rounded_rectangle((0,0,163,163),38,fill=255)
 sheet.paste(im.resize((164,164),Image.Resampling.LANCZOS),(x,y),mask)
 d.text((x,y+184),f'{i+1:02}   {name}',font=font(20),fill='#edeaff')
 sheet.paste(im.resize((64,64),Image.Resampling.LANCZOS),(44+i*104,695),mask.resize((64,64)))
sheet.save(out/'Kagegram-248.png')
for n in range(1,11):
 key=f'Kage{n:02}'
 folder=out/(key+'.alticon')
 folder.mkdir(exist_ok=True)
 with Image.open(out/(key+'.png')) as src:
  for suffix,px in {'@2x':120,'@3x':180,'Ipad':76,'Ipad@2x':152,'LargeIpad@2x':167,'NotificationIcon':20,'NotificationIcon@2x':40,'NotificationIcon@3x':60}.items():
   src.resize((px,px),Image.Resampling.LANCZOS).save(folder/(key+suffix+'.png'))

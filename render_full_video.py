from PIL import Image, ImageDraw, ImageFont
import pathlib, subprocess, math, runpy

ROOT = pathlib.Path(__file__).resolve().parent
source = (ROOT / 'christmas_card.py').read_text()
card = runpy.run_path(str(ROOT / 'christmas_card.py'))
FONTS = '/usr/share/fonts/truetype/dejavu/'
cache = {}
def font(size, family='sans'):
    key = (size, family)
    if key not in cache:
        name = {'sans':'DejaVuSans.ttf',
                'mono':'DejaVuSansMono.ttf',
                'serif':'DejaVuSerif.ttf'}[family]
        cache[key] = ImageFont.truetype(FONTS + name, size)
    return cache[key]

class PillowCanvas:
    """Render the exact draw_card function used by the Tk app."""
    def __init__(self, image):
        self.draw = ImageDraw.Draw(image)
    def delete(self, *args):
        pass
    def create_rectangle(self, *xy, **kw):
        self.draw.rectangle(xy, fill=kw.get('fill'),
            outline=kw.get('outline'), width=kw.get('width',1))
    def create_oval(self, *xy, **kw):
        self.draw.ellipse(xy, fill=kw.get('fill'))
    def create_polygon(self, points, **kw):
        self.draw.polygon(list(zip(points[::2],points[1::2])),
                          fill=kw.get('fill'))
    def create_text(self, x, y, **kw):
        self.draw.text((x,y), kw['text'], fill=kw['fill'],
            font=font(kw['font'][1], 'serif'), anchor='mm')

FPS = 15
TYPE_START = 1
TYPE_SECONDS = 13
RUN_AT = TYPE_START + TYPE_SECONDS + 1
DURATION = RUN_AT + 30
OUT = ROOT / 'Holiday_Greeting_45_Seconds.mp4'

def frame(seconds):
    image = Image.new('RGB',(1080,1350),'#06101e')
    d = ImageDraw.Draw(image)
    def text(words, y, size, color='#f5efd9'):
        d.text((540,y),words,font=font(size),fill=color,anchor='mm')
    if seconds < RUN_AT:
        text('A little code. A lot of joy.',73,43)
        text('THE COMPLETE PYTHON CARD',128,21,'#d9bb79')
        d.rounded_rectangle((30,191,1050,1220),18,
            fill='#101f31',outline='#30435a',width=2)
        d.rectangle((31,220,1049,252),fill='#1b2e44')
        text('christmas_card.py',222,21,'#c9d7e4')
        count = min(len(source),int(max(0,
            seconds-TYPE_START)/TYPE_SECONDS*len(source)))
        lines = source[:count].split('\n')
        visible = 30
        first = max(0,len(lines)-visible)
        for row,line in enumerate(lines[first:]):
            y = 280 + row*30
            d.text((48,y),str(first+row+1).rjust(3),
                font=font(19,'mono'),fill='#61768c')
            color = '#7fa28e' if line.strip().startswith('#') \
                else '#d9bd83' if "'" in line else '#a4dcd3'
            d.text((105,y),line,font=font(22,'mono'),fill=color)
        if int(seconds*3)%2:
            last=lines[-1]
            d.text((105+font(22,'mono').getlength(last),
                280+(len(lines[first:])-1)*30),'|',
                font=font(22,'mono'),fill='#fff3d4')
        fraction=count/len(source)
        d.rounded_rectangle((40,1260,1040,1267),3,fill='#1b2e44')
        if fraction:
            d.rounded_rectangle((40,1260,40+1000*fraction,1267),
                                3,fill='#d9bb79')
        status='Typing the full source code...'
        if count==len(source):status='Complete. Running christmas_card.py...'
        text(status,1301,21,'#afc2d3')
    else:
        text('CODE COMPLETE  /  OUTPUT',66,21,'#d9bb79')
        output=Image.new('RGB',(1080,1080))
        card['draw_card'](PillowCanvas(output),seconds-RUN_AT)
        image.paste(output,(0,135))
    return image

if __name__ == '__main__':
    print(f'{len(source)} characters; {len(source.splitlines())} lines; '
          f'{DURATION} seconds',flush=True)
    frame(18).save(ROOT.parent/'Complete_Code_Editor_Preview.png')
    frame(RUN_AT+4).save(ROOT.parent/'Complete_Code_Card_Preview.png')
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error',
        '-f','rawvideo','-pix_fmt','rgb24','-s','1080x1350',
        '-r',str(FPS),'-i','-','-an','-c:v','libx264',
        '-preset','ultrafast','-crf','21','-pix_fmt','yuv420p',
        '-movflags','+faststart',str(OUT)],stdin=subprocess.PIPE)
    for i in range(DURATION*FPS):
        p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close()
    if p.wait():raise RuntimeError('FFmpeg failed')
    print(OUT,flush=True)

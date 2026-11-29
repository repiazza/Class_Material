"""Renderiza a prévia estática por segmentos e preserva o MP4 fora do checkout."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FONT = Path('/usr/share/fonts/truetype/dejavu')
WIDTH, HEIGHT = 1080, 1920
VIDEO = 'V14-004'

def wrapped(draw, value, font, width):
    lines = ['']
    for word in value.split():
        candidate = f'{lines[-1]} {word}'.strip()
        if draw.textlength(candidate, font=font) > width:
            lines.append(word)
        else:
            lines[-1] = candidate
    return '\n'.join(lines)

def artwork(segment, material, chapter, index, total):
    path = chapter / segment['arquivo']
    assert hashlib.sha256(path.read_bytes()).hexdigest() == material['sha256']
    region = next(r for r in material['regioes'] if r['id'] == segment['regiao_id'])
    with Image.open(path) as im:
        if segment['quadro_indice_base_zero'] is not None:
            im.seek(segment['quadro_indice_base_zero'])
        box = tuple(round(a*b) for a,b in zip(region['bbox_normalizada'], (*im.size,*im.size)))
        cut = im.crop(box).convert('RGB')
    factor = min(960/cut.width, 920/cut.height)
    cut = cut.resize((round(cut.width*factor),round(cut.height*factor)),Image.Resampling.LANCZOS)
    canvas = Image.new('RGB',(WIDTH,HEIGHT),'#101721')
    draw = ImageDraw.Draw(canvas)
    def font(size, bold=False):
        return ImageFont.truetype(str(FONT / ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),size)
    draw.text((60,150),'TERMINAL I/O  /  LINGUAGEM C',font=font(28,True),fill='#7be1d1')
    title_font = font(74,True)
    draw.multiline_text((60,240),wrapped(draw,segment['funcao_visual'],title_font,960),font=title_font,fill='#f5f7fb',spacing=16)
    pos = ((WIDTH-cut.width)//2, 960-cut.height//2)
    canvas.paste(cut,pos)
    draw.line((60,1440,1020,1440),fill='#384654',width=3)
    note_font = font(48)
    draw.multiline_text((60,1515),wrapped(draw,segment['justificativa'],note_font,940),font=note_font,fill='#dfe8f1',spacing=14)
    draw.text((60,1795),'V14-004  /  PRÉVIA VISUAL',font=font(25,True),fill='#7be1d1')
    draw.text((1020,1795),f'{index:02} / {total:02}',font=font(25,True),fill='#7be1d1',anchor='ra')
    return canvas

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--saida', type=Path, default=Path('/workspace/artifacts/V14-004/V14-004.mp4'))
    args=parser.parse_args()
    output=args.saida.resolve()
    if output.is_relative_to(ROOT):
        parser.error('O MP4 deve ficar fora do checkout.')
    output.parent.mkdir(parents=True,exist_ok=True)
    plan=json.loads((ROOT/'editorial/montagens/14-004_Montagem.json').read_text())
    map_path=ROOT/plan['fontes']['mapa']['caminho']
    spatial=json.loads(map_path.read_text())
    chapter=ROOT/spatial['capitulo']
    materials={x['arquivo']: x for x in spatial['materiais']}
    segments=plan['segmentos']
    with tempfile.TemporaryDirectory(prefix='v14-004-') as temp:
        folder=Path(temp); files=[]
        for i,segment in enumerate(segments,1):
            card=folder/f'{i}.png'; clip=folder/f'{i}.mp4'
            artwork(segment,materials[segment['arquivo']],chapter,i,len(segments)).save(card)
            seconds=segment['duracao_ms_estimada']/1000
            subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',str(card),
                '-t',str(seconds),'-an','-c:v','libx264','-threads','3','-preset','fast','-tune','stillimage',
                '-crf','18','-pix_fmt','yuv420p',str(clip)],check=True)
            files.append(f"file '{clip.name}'")
        playlist=folder/'concat.txt'; playlist.write_text('\n'.join(files)+'\n')
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(playlist),
            '-c','copy','-movflags','+faststart',str(output)],check=True)

if __name__=='__main__':
    main()

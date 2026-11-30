"""Reproduz a referência V14-003 com o WAV já sintetizado, fora do checkout."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import wave

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
PLAN = ROOT / 'editorial/montagens/14-003_Montagem.json'

def verify(path, sha256):
    if hashlib.sha256(path.read_bytes()).hexdigest() != sha256:
        raise ValueError(f'Hash diverge: {path}')

def projection(segment, material, source):
    region = next(r for r in material['regioes'] if r['id'] == segment['regiao_id'])
    with Image.open(source) as image:
        if segment['quadro_indice_base_zero'] is not None:
            image.seek(segment['quadro_indice_base_zero'])
        box = tuple(round(a*b) for a,b in zip(region['bbox_normalizada'], image.size*2))
        crop = image.convert('RGB').crop(box)
    scale = min(1000/crop.width, 1350/crop.height)
    size = tuple(round(n*scale) for n in crop.size)
    frame = Image.new('RGB',(1080,1920),'#101923')
    frame.paste(crop.resize(size,Image.Resampling.LANCZOS),((1080-size[0])//2,(1920-size[1])//2))
    draw = ImageDraw.Draw(frame)
    draw.text((54,200),'TERMINAL I/O  /  V14-003',font=ImageFont.truetype(FONT,31),fill='#76e3d1')
    draw.text((54,285),segment['funcao_visual'],font=ImageFont.truetype(FONT,56),fill='#f5f7fc')
    draw.text((54,1730),'NARRAÇÃO SINTÉTICA DE REFERÊNCIA',font=ImageFont.truetype(FONT,30),fill='#76e3d1')
    return frame

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--audio',type=Path,required=True)
    parser.add_argument('--saida',type=Path,required=True)
    args=parser.parse_args()
    output=args.saida.resolve()
    if output.is_relative_to(ROOT):
        parser.error('O MP4 deve ficar fora do checkout.')
    plan=json.loads(PLAN.read_text())
    verify(args.audio,plan['audio']['sha256'])
    for source in [plan['fontes']['roteiro'],plan['fontes']['mapa'],*plan['fontes']['originais']]:
        verify(ROOT/source['caminho'],source['sha256'])
    spatial=json.loads((ROOT/plan['fontes']['mapa']['caminho']).read_text())
    chapter=ROOT/spatial['capitulo']
    materials={m['arquivo']:m for m in spatial['materiais']}
    with wave.open(str(args.audio),'rb') as wav:
        if wav.getnframes()*30 != wav.getframerate()*sum(s['duracao_quadros'] for s in plan['segmentos']):
            raise ValueError('Duração do WAV diverge do plano.')
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='v14003-') as tmp:
        folder=Path(tmp)
        clips=[]
        for segment in plan['segmentos']:
            stem=segment['id']
            card,clip=folder/f'{stem}.png',folder/f'{stem}.mp4'
            material=materials[segment['arquivo']]
            source=chapter/material['arquivo']
            verify(source,material['sha256'])
            projection(segment,material,source).save(card)
            subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',str(card),
                            '-frames:v',str(segment['duracao_quadros']),'-an','-c:v','libx264',
                            '-threads','3','-preset','ultrafast','-crf','18','-pix_fmt','yuv420p',str(clip)],check=True)
            clips.append(f"file '{clip.name}'")
        playlist=folder/'concat.txt'
        playlist.write_text('\n'.join(clips)+'\n')
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(playlist),
                        '-i',str(args.audio.resolve()),'-map','0:v:0','-map','1:a:0','-c:v','copy',
                        '-c:a','aac','-b:a','128k','-movflags','+faststart',str(output)],check=True)

if __name__=='__main__':
    main()

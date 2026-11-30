#!/usr/bin/env python3
"""Mixa VO + musica (com ducking pela VO) + SFX em tempos exatos e normaliza para -14 LUFS.

Uso: python3 mix_audio.py cues.json out.wav
cues.json:
{
 "duration": 19.6,
 "vo": "audio/vo.wav", "vo_delay": 0.3,
 "music": "audio/music.mp3", "music_start": 1.0, "music_vol": 0.42,
 "sfx": [[3.8, "sfx/whoosh.mp3", 0.3], [10.0, "sfx/click.mp3", 0.25]]
}
"""
import json, subprocess, sys
c = json.load(open(sys.argv[1])); out = sys.argv[2]; D = c['duration']
inp = ['-i', c['vo'], '-i', c['music']]
for t, f, v in c.get('sfx', []): inp += ['-i', f]
dl = int(c.get('vo_delay', 0.3) * 1000); ms = c.get('music_start', 0); mv = c.get('music_vol', 0.42)
fc = [f'[0:a]adelay={dl}|{dl},apad,atrim=0:{D},asplit=2[vo][vosc]',
      f'[1:a]atrim=start={ms}:end={ms + D + 1},asetpts=PTS-STARTPTS,volume={mv},afade=t=in:st=0:d=0.4,afade=t=out:st={D - 1.7}:d=1.7[m0]',
      '[m0][vosc]sidechaincompress=threshold=0.04:ratio=4:attack=30:release=350[mus]']
lab = []
for i, (t, f, v) in enumerate(c.get('sfx', [])):
    m = int(t * 1000); fc.append(f'[{i + 2}:a]volume={v},adelay={m}|{m}[s{i}]'); lab.append(f'[s{i}]')
fc.append('[vo][mus]' + ''.join(lab) + f'amix=inputs={2 + len(lab)}:normalize=0:duration=first,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=9[out]')
r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + inp + ['-filter_complex', ';'.join(fc), '-map', '[out]', '-ar', '48000', '-ac', '2', out])
sys.exit(r.returncode)

"""Palavras e pausas a partir do alinhamento da ElevenLabs. Uso: pausas.py PASTA PALAVRAS_MARCADAS(separadas por |)"""
import json,subprocess,sys,os,numpy as np,soundfile as sf
P=sys.argv[1]; marc=[m.strip().lower() for m in sys.argv[2].split('|')]
a=json.load(open(f'{P}/alinhamento-bruto.json'))
ch,st,en=a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']
W=[];cur=None
for c,s,e in zip(ch,st,en):
    if c.isspace():
        if cur: W.append(cur); cur=None
    else:
        if cur is None: cur=[s,e,c]
        else: cur[1]=e; cur[2]+=c
if cur: W.append(cur)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{P}/kile-v4-bruta.mp3','-ar','44100','-ac','1',f'{P}/tmp.wav'],check=True)
y,sr=sf.read(f'{P}/tmp.wav')
def limpa(s): return ''.join(c for c in s.lower() if c.isalnum() or c in 'áéíóúâêôãõçà')
CURTA,LONGA=0.15,0.45
cortes=[]
for i,(x,z) in enumerate(zip(W,W[1:])):
    g=z[0]-x[1]
    fim=' '.join(limpa(w[2]) for w in W[max(0,i-2):i+1])
    mx=LONGA if any(fim.endswith(m) for m in marc) and x[2][-1] in '.!?…"' else CURTA
    if g>mx: m=(x[1]+z[0])/2;t=g-mx;cortes.append((m-t/2,m+t/2))
out,last,fd=[],0,int(.005*sr)
for c0,c1 in cortes:
    seg=y[last:int(c0*sr)].copy()
    if len(seg)>2*fd: seg[-fd:]*=np.linspace(1,0,fd)
    if out and len(seg)>2*fd: seg[:fd]*=np.linspace(0,1,fd)
    out.append(seg); last=int(c1*sr)
seg=y[last:].copy(); seg[:fd]*=np.linspace(0,1,fd); out.append(seg)
sf.write(f'{P}/tmp2.wav',np.concatenate(out),sr)
T=lambda x: x-sum(c1-c0 for c0,c1 in cortes if x>=c1)
json.dump({'palavras':[[round(T(s),3),round(T(e),3),w] for s,e,w in W]},open(f'{P}/palavras.json','w',encoding='utf-8'),ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{P}/tmp2.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','44100','-b:a','320k',f'{P}/narracao.mp3'],check=True)
os.remove(f'{P}/tmp.wav');os.remove(f'{P}/tmp2.wav')
d=len(np.concatenate(out))/sr
print(len(cortes),'pausas encurtadas;',round(d,1),'s;',len(W),'palavras;',round(len(W)/d*60),'por minuto')

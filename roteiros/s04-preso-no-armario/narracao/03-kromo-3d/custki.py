# Uso: custki.py ENTRADA PALAVRAS.json SAIDA_PREFIXO FATOR
import json,subprocess,sys,numpy as np,soundfile as sf
ent,pal,pre,f=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
subprocess.run(['ffmpeg','-v','error','-y','-i',ent,'-af',f'atempo={f}','-ar','44100','-ac','1',pre+'-tmp.wav'],check=True)
y,sr=sf.read(pre+'-tmp.wav')
W=json.load(open(pal))['words']
for w in W: w['start']/=f; w['end']/=f
MAX=0.2; cortes=[]
for a,b in zip(W,W[1:]):
    g=b['start']-a['end']
    if g>MAX:
        m=(a['end']+b['start'])/2; t=g-MAX; cortes.append((m-t/2,m+t/2))
out=[];last=0;fd=int(0.005*sr)
for c0,c1 in cortes:
    i0,i1=int(c0*sr),int(c1*sr); seg=y[last:i0].copy()
    if len(seg)>2*fd: seg[-fd:]*=np.linspace(1,0,fd)
    if out and len(seg)>2*fd: seg[:fd]*=np.linspace(0,1,fd)
    out.append(seg); last=i1
seg=y[last:].copy(); seg[:fd]*=np.linspace(0,1,fd); out.append(seg)
sf.write(pre+'.wav',np.concatenate(out),sr)
def t(x): return x-sum(c1-c0 for c0,c1 in cortes if x>=c1)
for w in W: w['start']=round(t(w['start']),3); w['end']=round(t(w['end']),3)
json.dump({'words':W},open(pre+'-palavras.json','w'),ensure_ascii=False)
print(len(cortes),'pausas encurtadas; duração',round(len(np.concatenate(out))/sr,2))

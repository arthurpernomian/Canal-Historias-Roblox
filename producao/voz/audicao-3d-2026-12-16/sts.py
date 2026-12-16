import requests,sys,json
H={'xi-api-key':'proxy-injected'}
ent,vid,modelo,saida=sys.argv[1:5]
ajustes=json.loads(sys.argv[5]) if len(sys.argv)>5 else None
data={'model_id':modelo}
if ajustes: data['voice_settings']=json.dumps(ajustes)
r=requests.post(f'https://api.elevenlabs.io/v1/speech-to-speech/{vid}?output_format=mp3_44100_128',headers=H,data=data,files={'audio':open(ent,'rb')},timeout=300)
if r.status_code!=200: print(saida,'ERRO',r.status_code,r.text[:300]); sys.exit(1)
open(saida,'wb').write(r.content); print(saida,'ok')

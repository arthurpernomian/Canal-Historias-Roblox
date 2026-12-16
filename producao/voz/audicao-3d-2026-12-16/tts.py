import json,base64,requests,sys
H={'xi-api-key':'proxy-injected'}
vid,saida=sys.argv[1],sys.argv[2]; speed=float(sys.argv[3]) if len(sys.argv)>3 else 1.1
txt=open('texto.txt').read().strip()
corpo={'text':txt,'model_id':'eleven_v4','language_code':'pt','voice_settings':{'speed':speed}}
r=requests.post(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128',headers=H,json=corpo,timeout=300)
if r.status_code!=200: print(saida,'ERRO',r.status_code,r.text[:300]); sys.exit(1)
open(saida,'wb').write(r.content); print(saida,'ok')

import json,base64,requests
H={'xi-api-key':'proxy-injected'}
txt=open('texto.txt').read().strip()
corpo={'text':txt,'model_id':'eleven_v4','language_code':'pt','voice_settings':{'speed':1.1}}
r=requests.post('https://api.elevenlabs.io/v1/text-to-speech/36rVQA1AOIPwpA3Hg1tC/with-timestamps?output_format=mp3_44100_128',headers=H,json=corpo,timeout=900)
print(r.status_code)
if r.status_code!=200: print(r.text[:500]); raise SystemExit
d=r.json(); open('matheus.mp3','wb').write(base64.b64decode(d['audio_base64']))
json.dump(d['alignment'],open('matheus-alinhamento.json','w'),ensure_ascii=False)
print(d['alignment']['character_end_times_seconds'][-1])

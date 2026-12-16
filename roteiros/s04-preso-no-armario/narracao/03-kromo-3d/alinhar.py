import requests,json,sys
aud,txt,saida=sys.argv[1:4]
r=requests.post('https://api.elevenlabs.io/v1/forced-alignment',headers={'xi-api-key':'proxy-injected'},files={'file':open(aud,'rb')},data={'text':open(txt).read().strip()},timeout=600)
r.raise_for_status(); d=r.json()
json.dump({'words':[{'text':w['text'],'start':w['start'],'end':w['end'],'type':'word','loss':w.get('loss')} for w in d['words'] if w['text'].strip()]},open(saida,'w'),ensure_ascii=False)
print('palavras',sum(1 for w in d['words'] if w['text'].strip()))

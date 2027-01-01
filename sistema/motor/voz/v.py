"""python voz.py <voz> <modelo> <texto.txt> <salida.wav>   (la clave va en GEMINI_API_KEY)"""
import sys,os,json,base64,urllib.request,urllib.error
v,m,t,o=sys.argv[1:]
ESTILO="Narrador hombre, joven adulto, español latino neutro, sin acento de ningún país. Cercano e intrigante, como quien le cuenta un secreto a un amigo. Tranquilo y seguro, nunca gritado, nunca locutor de documental. Ritmo ágil, frases cortas, pausa mínima antes de cada giro. Arranca directo."
b=dict(model=m,input=[dict(type="user_input",content=[dict(type="text",text=open(t).read(),annotations=[dict(type="speech_metadata",style=ESTILO)])])],response_format=dict(type="audio"),generation_config=dict(speech_config=[dict(voice=v)]))
q=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]})
try: j=json.load(urllib.request.urlopen(q,timeout=110))
except urllib.error.HTTPError as e: sys.exit(f"{v} HTTP {e.code}: {e.read().decode()[:500]}")
for s in j.get("steps",[]):
    for c in s.get("content",[]):
        if c.get("type")=="audio": open(o,"wb").write(base64.b64decode(c["data"])); print(v,"ok",j.get("usage")); sys.exit()
print(v,json.dumps(j)[:500])

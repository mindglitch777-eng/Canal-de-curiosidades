"""Voz con Gemini TTS. La clave va sólo en la variable de entorno GEMINI_API_KEY.
python voz_gemini.py <salida.wav> <voz> "<texto>" """
import os, sys, json, base64, urllib.request, urllib.error, wave
MODELO = os.environ.get("GEMINI_TTS", "gemini-3.1-flash-tts-preview")
ESTILO = "Leé esto como narrador hombre argentino, de Buenos Aires, con acento rioplatense marcado (la ll y la y suenan 'sh'). Voz grave, cercana e intrigante, como quien revela un secreto; ritmo pausado y natural, nada de locutor de publicidad. Hacé una pausa de un segundo entre las dos frases. Decí sólo el texto:\n"


def decir(texto, voz, salida, estilo=ESTILO):
    q = dict(contents=[dict(parts=[dict(text=estilo + texto)])], generationConfig=dict(responseModalities=["AUDIO"], speechConfig=dict(voiceConfig=dict(prebuiltVoiceConfig=dict(voiceName=voz)))))
    r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent", json.dumps(q).encode(), {"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    try: j = json.load(urllib.request.urlopen(r, timeout=90))
    except urllib.error.HTTPError as e: sys.exit(f"HTTP {e.code}: {e.read().decode()[:700]}")
    p = j["candidates"][0]["content"]["parts"][0]["inlineData"]; sr = int(p["mimeType"].split("rate=")[1].split(";")[0]) if "rate=" in p["mimeType"] else 24000
    with wave.open(salida, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(base64.b64decode(p["data"]))
    return j.get("usageMetadata")


if __name__ == "__main__": print(sys.argv[2], decir(sys.argv[3], sys.argv[2], sys.argv[1]))

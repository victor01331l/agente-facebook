"""
Paso 5: Publica en Facebook simulando comportamiento humano natural.
- Delay aleatorio antes de publicar
- Alterna entre solo foto, solo video, o ambos
- Varía el formato del caption
- Nunca publica exactamente igual dos veces
"""
import os, json, requests, time, random
from datetime import datetime

TOKEN   = os.environ["FB_PAGE_TOKEN"]
PAGE_ID = os.environ["FB_PAGE_ID"]
BASE    = f"https://graph.facebook.com/v19.0/{PAGE_ID}"


def espera_humana():
    """
    Espera un tiempo aleatorio antes de publicar.
    Simula que una persona abrió Facebook y decidió publicar.
    Entre 30 segundos y 4 minutos de delay natural.
    """
    segundos = random.randint(30, 240)
    print(f"⏳ Esperando {segundos}s antes de publicar (comportamiento natural)...")
    time.sleep(segundos)


def construir_caption(contenido):
    """
    Genera el caption con variaciones naturales.
    No siempre el mismo formato — como lo haría una persona real.
    """
    frase  = contenido.get("frase", "")
    sub    = contenido.get("subtitulo")
    tags   = contenido.get("hashtags", "#motivacion")

    # 4 estilos de caption diferentes — rota aleatoriamente
    estilo = random.randint(1, 4)

    if estilo == 1:
        # Estilo directo
        caption = frase
        if sub:
            caption += f"\n\n— {sub}"
        caption += f"\n.\n.\n{tags}"

    elif estilo == 2:
        # Estilo con pregunta al inicio
        preguntas = [
            "¿Qué piensas de esto? 👇",
            "Comparte si te llegó al alma 🙌",
            "¿Estás de acuerdo? 💬",
            "Guarda esto para cuando lo necesites 🔖",
            "Etiqueta a alguien que necesita leer esto 👇"
        ]
        caption = f"{random.choice(preguntas)}\n\n{frase}"
        if sub:
            caption += f"\n\n— {sub}"
        caption += f"\n.\n{tags}"

    elif estilo == 3:
        # Estilo minimalista sin hashtags al final
        caption = frase
        if sub:
            caption += f"\n\n✨ {sub}"
        # Hashtags mezclados dentro del texto
        caption += f"\n\n{tags}"

    else:
        # Estilo con emoji de apertura
        emojis = ["💡", "🔥", "⚡", "🌟", "💪", "🧠", "✨", "🎯"]
        emoji  = random.choice(emojis)
        caption = f"{emoji} {frase}"
        if sub:
            caption += f"\n\n{sub}"
        caption += f"\n.\n{tags}"

    return caption


def decidir_que_publicar():
    """
    No siempre publica foto + video. Varía como lo haría una persona.
    - 40% solo foto
    - 30% solo video/reel
    - 30% ambos
    """
    opciones = ["foto", "video", "ambos", "foto", "ambos", "video", "foto", "ambos", "foto", "video"]
    return random.choice(opciones)


def publicar_foto(caption):
    print("📸 Publicando imagen...")
    with open("imagen_final.jpg", "rb") as f:
        resp = requests.post(
            f"{BASE}/photos",
            data={"caption": caption, "access_token": TOKEN},
            files={"source": f}
        )
    data = resp.json()
    if "id" in data:
        print(f"✅ Foto publicada — ID: {data['id']}")
        return True
    else:
        print(f"❌ Error foto: {data}")
        return False


def publicar_video(caption):
    print("🎬 Publicando Reel...")
    with open("video_final.mp4", "rb") as f:
        resp = requests.post(
            f"{BASE}/videos",
            data={
                "description": caption,
                "access_token": TOKEN,
                "published": "true"
            },
            files={"source": f}
        )
    data = resp.json()
    if "id" in data:
        print(f"✅ Reel publicado — ID: {data['id']}")
        return True
    else:
        print(f"❌ Error Reel: {data}")
        return False


if __name__ == "__main__":
    with open("contenido.json", "r", encoding="utf-8") as f:
        contenido = json.load(f)

    caption = construir_caption(contenido)
    print(f"\n📝 Caption generado:\n{caption}\n")

    # Espera natural antes de publicar
    espera_humana()

    # Decidir qué publicar esta vez
    que_publicar = decidir_que_publicar()
    print(f"📋 Decisión: publicar → {que_publicar}")

    if que_publicar == "foto":
        publicar_foto(caption)

    elif que_publicar == "video":
        publicar_video(caption)

    else:  # ambos
        publicar_foto(caption)
        # Pausa entre publicaciones como lo haría una persona
        pausa = random.randint(60, 180)
        print(f"⏳ Pausa de {pausa}s entre foto y video...")
        time.sleep(pausa)
        publicar_video(caption)

    print("\n🎉 Publicación completada")

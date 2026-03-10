"""
Paso 5: Publica en Facebook simulando comportamiento humano.
- NUNCA publica foto y video al mismo tiempo (evita posts dobles)
- Alterna entre foto y video en días distintos
- Delay aleatorio antes de publicar
- 4 estilos de caption diferentes
"""
import os, json, requests, time, random
from datetime import datetime

TOKEN   = os.environ["FB_PAGE_TOKEN"]
PAGE_ID = os.environ["FB_PAGE_ID"]
BASE    = f"https://graph.facebook.com/v19.0/{PAGE_ID}"


def espera_humana():
    """Espera aleatoria de 1 a 5 minutos antes de publicar."""
    segundos = random.randint(60, 300)
    print(f"⏳ Esperando {segundos}s antes de publicar...")
    time.sleep(segundos)


def construir_caption(contenido):
    """4 estilos de caption — varía cada vez."""
    frase = contenido.get("frase", "")
    sub   = contenido.get("subtitulo")
    tags  = contenido.get("hashtags", "#motivacion")

    estilo = random.randint(1, 4)

    if estilo == 1:
        caption = frase
        if sub:
            caption += f"\n\n— {sub}"
        caption += f"\n.\n.\n{tags}"

    elif estilo == 2:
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
        caption = frase
        if sub:
            caption += f"\n\n✨ {sub}"
        caption += f"\n\n{tags}"

    else:
        emojis = ["💡", "🔥", "⚡", "🌟", "💪", "🧠", "✨", "🎯"]
        caption = f"{random.choice(emojis)} {frase}"
        if sub:
            caption += f"\n\n{sub}"
        caption += f"\n.\n{tags}"

    return caption


def decidir_formato():
    """
    Decide si publicar foto o video — NUNCA los dos juntos.
    Alterna basado en el día y hora para variar naturalmente.
    - Días pares + mañana  → foto
    - Días pares + tarde   → video
    - Días impares + mañana → video
    - Días impares + tarde  → foto
    """
    dia  = datetime.now().timetuple().tm_yday
    hora = datetime.now().hour

    if dia % 2 == 0:
        return "foto" if hora < 15 else "video"
    else:
        return "video" if hora < 15 else "foto"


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
    print(f"\n📝 Caption:\n{caption}\n")

    # Espera natural
    espera_humana()

    # Publicar UNO solo — foto O video, nunca ambos
    formato = decidir_formato()
    print(f"📋 Publicando como: {formato}")

    if formato == "foto":
        publicar_foto(caption)
    else:
        publicar_video(caption)

    print("\n🎉 Publicación completada")

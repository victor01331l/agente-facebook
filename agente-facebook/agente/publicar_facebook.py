"""
Paso 5: Publica imagen + Reel en Facebook usando la Graph API.
Gratis, sin límite de publicaciones.
"""
import os, json, requests, time

TOKEN   = os.environ["FB_PAGE_TOKEN"]
PAGE_ID = os.environ["FB_PAGE_ID"]
BASE    = f"https://graph.facebook.com/v19.0/{PAGE_ID}"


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
        print(f"✅ Foto publicada — Post ID: {data['id']}")
    else:
        print(f"❌ Error al publicar foto: {data}")
    return data


def publicar_reel(caption):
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
        print(f"✅ Reel publicado — Video ID: {data['id']}")
    else:
        print(f"❌ Error al publicar Reel: {data}")
    return data


def construir_caption(contenido):
    partes = [contenido.get("frase", "")]
    sub = contenido.get("subtitulo")
    if sub:
        partes.append(f"\n— {sub}")
    partes.append(f"\n.\n{contenido.get('hashtags', '#motivacion')}")
    return "\n".join(partes)


if __name__ == "__main__":
    with open("contenido.json", "r", encoding="utf-8") as f:
        contenido = json.load(f)

    caption = construir_caption(contenido)
    print(f"\nCaption:\n{caption}\n")

    publicar_foto(caption)
    time.sleep(5)
    publicar_reel(caption)

    print("\n🎉 ¡Publicación completa! Foto + Reel en Facebook")

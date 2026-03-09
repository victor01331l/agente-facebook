"""
Paso 2: Decide y descarga la imagen de fondo.
- Intenta fal.ai primero si la categoría lo requiere
- Si fal.ai falla (sin saldo o error) → usa Unsplash automáticamente
- 100% de posts funcionan siempre, con o sin saldo en fal.ai
"""
import os, json, requests

UNSPLASH_KEY = os.environ["UNSPLASH_ACCESS_KEY"]
FAL_KEY      = os.environ.get("FAL_KEY", "")


def descargar_unsplash(query):
    """Foto real profesional de Unsplash. Gratis siempre."""
    print(f"🖼️  Unsplash: buscando '{query}'...")

    resp = requests.get(
        "https://api.unsplash.com/photos/random",
        params={
            "query": query,
            "orientation": "portrait",
            "content_filter": "high",
            "client_id": UNSPLASH_KEY
        },
        timeout=20
    )
    data = resp.json()

    if "errors" in data:
        raise Exception(f"Error Unsplash: {data['errors']}")

    img_url  = data["urls"]["regular"]
    img_resp = requests.get(img_url, timeout=30)

    with open("fondo_raw.jpg", "wb") as f:
        f.write(img_resp.content)

    print(f"✅ Foto de {data['user']['name']} descargada (Unsplash, gratis)")


def generar_fal_flux(estilo):
    """
    Imagen AI con FLUX.1-schnell ($0.003).
    Lanza excepción si falla para activar el respaldo.
    """
    print(f"🎨 fal.ai FLUX: generando fondo épico...")

    if not FAL_KEY:
        raise Exception("FAL_KEY no configurada")

    prompt = (
        f"{estilo}, "
        "NO text, NO words, NO letters, NO writing, "
        "ultra high quality, cinematic, 4k, dramatic lighting"
    )

    resp = requests.post(
        "https://fal.run/fal-ai/flux/schnell",
        headers={
            "Authorization": f"Key {FAL_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "prompt": prompt,
            "image_size": "portrait_4_3",
            "num_inference_steps": 4,
            "num_images": 1,
            "enable_safety_checker": True
        },
        timeout=60
    )
    result = resp.json()

    if "images" not in result or not result["images"]:
        raise Exception(f"Error fal.ai: {result}")

    img_url  = result["images"][0]["url"]
    img_resp = requests.get(img_url, timeout=30)

    with open("fondo_raw.jpg", "wb") as f:
        f.write(img_resp.content)

    print(f"✅ Imagen FLUX generada ($0.003)")


def seleccionar_y_descargar():
    with open("contenido.json", "r", encoding="utf-8") as f:
        contenido = json.load(f)

    cat             = contenido["categoria"]
    fuente          = cat["fuente"]
    query_respaldo  = cat.get("query_respaldo", "nature landscape beautiful")

    if fuente == "unsplash":
        # Categoría Unsplash — directo, sin pasar por fal.ai
        descargar_unsplash(cat["query"])

    else:
        # Categoría fal.ai — intenta, si falla usa Unsplash de respaldo
        try:
            generar_fal_flux(cat["estilo"])
        except Exception as e:
            print(f"⚠️  fal.ai no disponible ({e})")
            print(f"🔄 Usando Unsplash de respaldo...")
            descargar_unsplash(query_respaldo)


if __name__ == "__main__":
    seleccionar_y_descargar()

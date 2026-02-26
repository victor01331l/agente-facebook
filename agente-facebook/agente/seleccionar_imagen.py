"""
Paso 2: Decide la fuente de imagen según la categoría del contenido.
- Unsplash → fotos reales profesionales (GRATIS)
- fal.ai FLUX.1-schnell → imágenes AI épicas ($0.003 c/u)
"""
import os, json, requests

UNSPLASH_KEY = os.environ["UNSPLASH_ACCESS_KEY"]
FAL_KEY = os.environ["FAL_KEY"]

def descargar_unsplash(query):
    """Foto real profesional de Unsplash. 50 requests/hora gratis."""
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

    img_url = data["urls"]["regular"]  # 1080px ancho
    img_resp = requests.get(img_url, timeout=30)

    with open("fondo_raw.jpg", "wb") as f:
        f.write(img_resp.content)

    print(f"✅ Foto de {data['user']['name']} (Unsplash, gratis)")


def generar_fal_flux(estilo):
    """
    Imagen AI con FLUX.1-schnell. Costo: $0.003 por imagen.
    Sin texto ni letras en el resultado — el texto lo pone Pillow.
    """
    print(f"🎨 fal.ai FLUX: generando fondo épico...")

    prompt = (
        f"{estilo}, "
        "NO text, NO words, NO letters, NO writing, NO numbers, "
        "ultra high quality, cinematic composition, 4k, "
        "dramatic professional lighting, photorealistic"
    )

    headers = {
        "Authorization": f"Key {FAL_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "prompt": prompt,
        "image_size": "portrait_4_3",
        "num_inference_steps": 4,
        "num_images": 1,
        "enable_safety_checker": True
    }

    # Enviar solicitud
    resp = requests.post(
        "https://fal.run/fal-ai/flux/schnell",
        headers=headers,
        json=payload,
        timeout=60
    )
    result = resp.json()

    if "images" not in result or not result["images"]:
        raise Exception(f"Error fal.ai: {result}")

    img_url = result["images"][0]["url"]
    img_resp = requests.get(img_url, timeout=30)

    with open("fondo_raw.jpg", "wb") as f:
        f.write(img_resp.content)

    print(f"✅ Imagen FLUX generada ($0.003)")


def seleccionar_y_descargar():
    with open("contenido.json", "r", encoding="utf-8") as f:
        contenido = json.load(f)

    cat = contenido["categoria"]

    if cat["fuente"] == "unsplash":
        descargar_unsplash(cat["query"])
    else:
        generar_fal_flux(cat["estilo"])


if __name__ == "__main__":
    seleccionar_y_descargar()

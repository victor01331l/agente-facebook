"""
Paso 1: Genera frase + título + metadatos con Groq (Llama 3.3 70B).
Todas las categorías tienen Unsplash de respaldo por si fal.ai no tiene saldo.
"""
import os, json, random
from datetime import datetime
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

# Todas las categorías tienen query de Unsplash como respaldo
CATEGORIAS = [
    {
        "nombre": "motivacion",
        "fuente": "unsplash",
        "query": "golden sunrise mountain inspiration",
        "query_respaldo": "sunrise sky inspiration"
    },
    {
        "nombre": "filosofia",
        "fuente": "fal",
        "estilo": "ancient greek marble temple, golden hour, cinematic, epic",
        "query_respaldo": "ancient ruins stone architecture dramatic sky"
    },
    {
        "nombre": "guerrero",
        "fuente": "fal",
        "estilo": "spartan warrior dark armor, dramatic moody lighting, epic cinematic",
        "query_respaldo": "dark dramatic storm mountains warrior"
    },
    {
        "nombre": "amor_propio",
        "fuente": "unsplash",
        "query": "peaceful nature flowers bloom calm light",
        "query_respaldo": "flowers nature peaceful calm"
    },
    {
        "nombre": "financiero",
        "fuente": "unsplash",
        "query": "modern city skyline business tower sunset",
        "query_respaldo": "city buildings architecture success"
    },
    {
        "nombre": "poesia",
        "fuente": "fal",
        "estilo": "surreal dreamlike forest mist, ethereal soft colors, artistic",
        "query_respaldo": "misty forest fog ethereal nature"
    },
    {
        "nombre": "liderazgo",
        "fuente": "unsplash",
        "query": "mountain summit clouds achievement sky",
        "query_respaldo": "mountain peak summit sky"
    },
    {
        "nombre": "exito",
        "fuente": "fal",
        "estilo": "powerful storm lightning over ocean, dramatic dark cinematic 4k",
        "query_respaldo": "dramatic storm ocean lightning power"
    },
]

TEMAS = {
    "motivacion":  ["El esfuerzo diario", "No te rindas", "Tu momento es ahora", "Levántate más fuerte"],
    "filosofia":   ["Sabiduría estoica", "Marco Aurelio", "Epicteto y la libertad", "Sócrates y la duda"],
    "guerrero":    ["La disciplina es libertad", "El dolor templa el alma", "Forja tu carácter", "Suda en el entrenamiento"],
    "amor_propio": ["Cuídate primero", "No te castigues", "Mereces lo mejor", "Tu paz es sagrada"],
    "financiero":  ["Mentalidad de abundancia", "Invierte en ti", "El tiempo es dinero", "Piensa a largo plazo"],
    "poesia":      ["Cicatrices que iluminan", "El alma resiliente", "Palabras que sanan", "La noche antes del alba"],
    "liderazgo":   ["El que sirve lidera", "Tu ejemplo es tu voz", "Decisiones difíciles", "El peso de guiar"],
    "exito":       ["Consistencia sobre intensidad", "El proceso importa", "Cada día cuenta", "Persiste cuando duele"],
}

def obtener_categoria():
    dia  = datetime.now().timetuple().tm_yday
    slot = datetime.now().hour // 5
    return CATEGORIAS[(dia * 5 + slot) % len(CATEGORIAS)]

def generar_contenido():
    categoria = obtener_categoria()
    tema = random.choice(TEMAS[categoria["nombre"]])

    prompt = f"""Eres experto en contenido motivacional en español para Facebook.
Tema: {tema} | Categoría: {categoria["nombre"]}

Responde SOLO con este JSON válido (sin markdown, sin texto extra):
{{
  "titulo": "3-5 palabras en MAYÚSCULAS para el encabezado. Ej: SOBRE LA DISCIPLINA",
  "frase": "Frase poderosa y original. Máximo 35 palabras. 2-4 líneas. Sin clichés. Ortografía perfecta con tildes.",
  "subtitulo": "Frase de cierre breve o atribución. Puede ser null.",
  "hashtags": "#motivacion #mentalidad #reflexion #exito #superacion #frases #crecimiento #vida"
}}

REGLAS:
- Tildes correctas: é á ó ú ñ í
- Original, no clichés como 'el cielo es el límite'
- Que impacte desde la primera línea
- Tono profundo, no cursi"""

    resp = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.85,
        max_tokens=400
    )

    texto = resp.choices[0].message.content.strip()
    for tag in ["```json", "```"]:
        texto = texto.replace(tag, "")

    datos = json.loads(texto.strip())
    datos["categoria"] = categoria

    with open("contenido.json", "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)

    print(f"✅ Contenido generado")
    print(f"   Título : {datos['titulo']}")
    print(f"   Frase  : {datos['frase'][:60]}...")
    print(f"   Fuente : {categoria['fuente']} (respaldo: Unsplash)")

if __name__ == "__main__":
    generar_contenido()

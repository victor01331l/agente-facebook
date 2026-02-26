# 🤖 Agente IA Facebook
Publica automáticamente 5 posts/día en Facebook con imágenes de alta calidad.

## ⚙️ Secrets necesarios en GitHub
Ve a tu repo → Settings → Secrets and variables → Actions → New repository secret

| Secret | Cómo obtenerlo |
|---|---|
| `GROQ_API_KEY` | [console.groq.com](https://console.groq.com) → API Keys (GRATIS) |
| `UNSPLASH_ACCESS_KEY` | [unsplash.com/developers](https://unsplash.com/developers) → New Application (GRATIS) |
| `FAL_KEY` | [fal.ai](https://fal.ai) → Dashboard → API Keys (depositar $5, dura meses) |
| `FB_PAGE_TOKEN` | [developers.facebook.com/tools/explorer](https://developers.facebook.com/tools/explorer) |
| `FB_PAGE_ID` | facebook.com/tu-pagina → Configuración → Información de la página |

## 🚀 Cómo probar manualmente
1. Ve a la pestaña **Actions** de tu repositorio
2. Haz clic en **"Agente IA Facebook"**
3. Haz clic en **"Run workflow"** → **"Run workflow"**
4. Observa los logs en tiempo real

## 💰 Costo estimado
- ~135 posts/mes → **$0.20/mes** (solo fal.ai, resto gratis)

"""
Paso 4: Convierte la imagen en un Reel con efecto Ken Burns.
FFmpeg: gratis, resultado cinematográfico de 15 segundos.
"""
import subprocess, os

def crear_reel(duracion=15):
    """Video 1080x1350 con zoom suave + fade in/out."""
    print("🎬 Creando Reel con efecto Ken Burns...")

    filtro = (
        f"zoompan="
        f"z='if(lte(zoom,1.0),1.0,min(1.08,zoom+0.0005))':"
        f"d={duracion * 25}:"
        f"x='iw/2-(iw/zoom/2)':"
        f"y='ih/2-(ih/zoom/2)':"
        f"s=1080x1350:fps=25,"
        f"fade=t=in:st=0:d=1.2,"
        f"fade=t=out:st={duracion - 1.2}:d=1.2"
    )

    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-framerate", "25",
        "-i", "imagen_final.jpg",
        "-vf", filtro,
        "-t", str(duracion),
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "23",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        "video_final.mp4"
    ]

    resultado = subprocess.run(cmd, capture_output=True, text=True)

    if resultado.returncode == 0:
        size_mb = os.path.getsize("video_final.mp4") / 1024 / 1024
        print(f"✅ Reel creado: {duracion}s — {size_mb:.1f} MB")
    else:
        print("⚠️ Error con efectos, creando video simple...")
        subprocess.run([
            "ffmpeg", "-y", "-loop", "1",
            "-i", "imagen_final.jpg",
            "-t", str(duracion),
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "video_final.mp4"
        ])
        print("✅ Video simple creado")


if __name__ == "__main__":
    crear_reel()

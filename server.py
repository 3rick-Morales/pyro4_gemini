import os
import Pyro4
import PIL.Image
from io import BytesIO
from google import genai
from google.genai import types

@Pyro4.expose
class ServicioGemini:
    """Servicio remoto que usa Gemini para texto e imágenes."""

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("Falta la variable de entorno GEMINI_API_KEY")

        self.client = genai.Client(api_key=api_key)

    def preguntar_gemini(self, pregunta):
        """Envía una pregunta de texto al modelo Gemini."""
        try:
            respuesta = self.client.models.generate_content(
                model="gemini-2.5-pro",
                contents=[pregunta]
            )
            return respuesta.text.strip()
        except Exception as e:
            return f"Error consultando Gemini: {e}"

    def generar_imagen(self, descripcion):
        """Genera una imagen con Gemini y la guarda localmente."""
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash-image",
                contents=[descripcion],
            )

            guardadas = []
            # Recorremos las partes del contenido generado
            for i, part in enumerate(response.candidates[0].content.parts):
                if part.text is not None:
                    print(part.text)
                elif part.inline_data is not None:
                    image = PIL.Image.open(BytesIO(part.inline_data.data))
                    nombre_archivo = f"imagen_generada_{i+1}.png"
                    image.save(nombre_archivo)
                    guardadas.append(nombre_archivo)

            if guardadas:
                return f"Imagen(es) guardada(s): {', '.join(guardadas)}"
            else:
                return "No se generaron imágenes."

        except Exception as e:
            return f"Error generando imagen: {e}"


def main():
    servicio = ServicioGemini()
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS()
    uri = daemon.register(servicio)
    ns.register("ServicioGemini", uri)

    print("Servicio remoto 'ServicioGemini' registrado correctamente.")
    print("Esperando conexiones de clientes...")
    daemon.requestLoop()


if __name__ == "__main__":
    main()

from excepciones.paranoiaerror import ParanoiaError
import random

class Paranoia:
    def __init__(self, prompt: str):
        self.prompt = prompt

    def responder(self):

        if self.prompt == "tonta":
            raise ParanoiaError("Viejo eso no esta bien")
        elif self.prompt == "matar":
            raise ParanoiaError("Matar no es bueno")
        elif self.prompt == "feo":
            raise ParanoiaError("Yo soy muy guapo tú eres el feo")
        else:
            respuestas = [
            "jaja ¿para qué quieres saber eso? saludos", 
            "ni tú sabes eso y me estás preguntando a mí", 
            "yo solo sé que no sé nada", 
            "puede que sí, puede que no, pero lo más seguro es que quién sabe xD",
            "simón, al rato..."]
            respuesta_aleatoria = random.choice(respuestas)
            

        return f"{respuesta_aleatoria}"

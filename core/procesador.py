# core/procesador.py

class ProcesadorTexto:
    """Lógica pura. Se puede testear desde la consola directamente."""
    def __init__(self, ruta_archivo):
        self.ruta = ruta_archivo

    def contar_palabras(self):
        try:
            with open(self.ruta, 'r', encoding='utf-8') as f:
                contenido = f.read()
            return len(contenido.split())
        except Exception as e:
            return f"Error: {str(e)}"


from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import Tool
from datetime import datetime

# Herramienta para guardar datos en un archivo de texto
# Usando librerias clasicas de langchain
def save_to_file(content: str, filename: str = "output.txt") -> str:
    # Guarda el contenido en un archivo de texto y devuelve el nombre del archivo."""
    timestamp = datetime.now().strftime("%Y-%m-%d_%H:%M:%S")
    formatted_text = f"---\n# Guardado el {timestamp}\n---\n\n{content}"
    with open(filename, "a", encoding="utf-8") as file:
        file.write(formatted_text + "\n")
    return f"Contenido guardado en {filename}"

save_tool = Tool(
    name="save_data_to_file",
    func=save_to_file,
    description="Guarda el contenido proporcionado en un archivo de texto."
)

# Herramienta para obtener la hora actual
# usando el decorador @tool para definir una herramienta simple
from langchain.tools import tool
@tool
def gets_time() -> str:
    """Devuelve la hora y fecha actual en formato legible.""" 
    # implementar este docstring es sumante clave para entender la funcion de la herramienta
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"---\n# Hoy es {timestamp}\n"

# Configura la herramienta de Wikipedia
api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=200, lang="es")
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)
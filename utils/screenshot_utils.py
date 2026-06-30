"""
Utilidad para capturar evidencia cuando una prueba falla.
Para APIs, guarda información de la respuesta y el error en un archivo de texto.
"""
import os
import json
from datetime import datetime

def capture_failure_info(test_name: str, response=None, error: str = None) -> str:
    """
    Genera un archivo de texto con información detallada del fallo.

    Args:
        test_name (str): Nombre del test que falló.
        response (requests.Response, optional): Objeto respuesta de la API.
        error (str, optional): Mensaje de error o traceback.

    Returns:
        str: Ruta del archivo generado.
    """
    failures_dir = "failures"
    if not os.path.exists(failures_dir):
        os.makedirs(failures_dir)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{test_name}_{timestamp}.txt"
    filepath = os.path.join(failures_dir, filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f"Test fallido: {test_name}\n")
        f.write(f"Timestamp: {timestamp}\n")
        f.write("=" * 60 + "\n")

        if response is not None:
            f.write(f"Status code: {response.status_code}\n")
            f.write(f"Headers: {response.headers}\n")
            try:
                body = response.json()
                f.write(f"Body (JSON):\n{json.dumps(body, indent=2, ensure_ascii=False)}\n")
            except:
                f.write(f"Body (text): {response.text}\n")

        if error:
            f.write("\n" + "=" * 60 + "\n")
            f.write(f"Error:\n{error}\n")

    return filepath
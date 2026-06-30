"""
Configuración del sistema de logging.
Crea un logger con salida a consola y a archivo.
"""
import logging
import os
from datetime import datetime

def setup_logger(name: str = "test_logger", log_file: str = None) -> logging.Logger:
    """
    Configura y retorna un logger con handlers para consola y archivo.

    Args:
        name (str): Nombre del logger.
        log_file (str, optional): Ruta del archivo de log. Si no se especifica,
                                  se genera con timestamp.

    Returns:
        logging.Logger: Logger configurado.
    """
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    if log_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = os.path.join(log_dir, f"test_run_{timestamp}.log")

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Evitar duplicación de handlers si ya existen
    if logger.handlers:
        return logger

    # Handler para archivo (nivel DEBUG)
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)

    # Handler para consola (nivel INFO)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # Formato común
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
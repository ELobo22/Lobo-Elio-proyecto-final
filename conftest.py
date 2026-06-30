"""
Configuración global de pytest.
Define fixtures, hooks para captura de fallos y creación de directorios.
"""
import os
import pytest
from utils.logger import setup_logger
from utils.screenshot_utils import capture_failure_info
from pages.api_client import JSONPlaceholderAPI

# -------------------- Hooks de pytest --------------------
def pytest_configure(config):
    """Crea los directorios necesarios para reportes, logs y evidencias."""
    os.makedirs("reports", exist_ok=True)
    os.makedirs("logs", exist_ok=True)
    os.makedirs("failures", exist_ok=True)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook que se ejecuta después de cada prueba.
    Si la prueba falla, captura la información y genera evidencia.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        test_name = item.name
        # Obtener la respuesta almacenada en el item (si existe)
        response = getattr(item, "_response", None)
        # Obtener el traceback del error
        error = str(report.longrepr) if report.longrepr else None
        # Generar el archivo de evidencia
        capture_failure_info(test_name, response=response, error=error)

# -------------------- Fixtures --------------------
@pytest.fixture(scope="session")
def api_client():
    """
    Fixture que proporciona una instancia del cliente API.
    Scope session para reutilizar la sesión en todas las pruebas.
    """
    return JSONPlaceholderAPI()

@pytest.fixture(scope="session")
def logger():
    """
    Fixture que proporciona un logger configurado.
    """
    return setup_logger("test_logger")

@pytest.fixture
def capture_response(request):
    """
    Fixture que captura la respuesta de una prueba y la almacena en el nodo
    para que el hook pytest_runtest_makereport pueda usarla en caso de fallo.
    """
    def _capture(response):
        request.node._response = response
    return _capture


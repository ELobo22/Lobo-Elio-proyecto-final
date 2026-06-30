"""
Módulo base para interacciones con API.
Proporciona métodos comunes para realizar peticiones HTTP.
"""
import requests
import logging

class BaseAPI:
    """Clase base para interacciones con API"""

    def __init__(self, base_url: str):
        """
        Inicializa el cliente API.

        Args:
            base_url (str): URL base de la API.
        """
        self.base_url = base_url
        self.session = requests.Session()
        self.logger = logging.getLogger(__name__)

    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        """
        Realiza una petición HTTP.

        Args:
            method (str): Método HTTP (GET, POST, PUT, DELETE, etc.)
            endpoint (str): Endpoint (ruta) relativo a la base_url.
            **kwargs: Argumentos adicionales para requests (params, json, headers, etc.)

        Returns:
            requests.Response: Objeto respuesta.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        self.logger.debug(f"Request: {method} {url} - kwargs: {kwargs}")
        response = self.session.request(method, url, **kwargs)
        self.logger.debug(f"Response: {response.status_code} - {response.text[:200]}")
        return response

    def get(self, endpoint: str, params: dict = None, headers: dict = None) -> requests.Response:
        """Realiza una petición GET."""
        return self._request('GET', endpoint, params=params, headers=headers)

    def post(self, endpoint: str, data: dict = None, json: dict = None, headers: dict = None) -> requests.Response:
        """Realiza una petición POST."""
        return self._request('POST', endpoint, data=data, json=json, headers=headers)

    def put(self, endpoint: str, data: dict = None, json: dict = None, headers: dict = None) -> requests.Response:
        """Realiza una petición PUT."""
        return self._request('PUT', endpoint, data=data, json=json, headers=headers)

    def delete(self, endpoint: str, headers: dict = None) -> requests.Response:
        """Realiza una petición DELETE."""
        return self._request('DELETE', endpoint, headers=headers)
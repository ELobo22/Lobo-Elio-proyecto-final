"""
Pruebas para el endpoint /posts de JSONPlaceholder.
Cubre métodos GET, POST y DELETE.
"""
import pytest

pytestmark = pytest.mark.smoke

class TestPostsAPI:
    """Conjunto de pruebas para el recurso Posts"""

    def test_get_all_posts(self, api_client, logger, capture_response):
        """Verifica que GET /posts devuelva una lista no vacía."""
        logger.info("Ejecutando test: test_get_all_posts")
        response = api_client.get_posts()
        capture_response(response)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert isinstance(data, list), "Response should be a list"
        assert len(data) > 0, "List should not be empty"
        logger.info(f"Obtenidos {len(data)} posts")

    def test_get_single_post(self, api_client, logger, capture_response):
        """Verifica que GET /posts/{id} devuelva el post correcto."""
        logger.info("Ejecutando test: test_get_single_post")
        post_id = 1
        response = api_client.get_post(post_id)
        capture_response(response)
        assert response.status_code == 200
        data = response.json()
        assert data['id'] == post_id, f"Expected id {post_id}, got {data['id']}"
        assert 'title' in data
        assert 'body' in data
        logger.info(f"Post {post_id} obtenido correctamente")

    def test_create_post(self, api_client, logger, capture_response):
        """Verifica que POST /posts cree un nuevo recurso (simulado)."""
        logger.info("Ejecutando test: test_create_post")
        new_post = {
            "title": "foo",
            "body": "bar",
            "userId": 1
        }
        response = api_client.create_post(new_post)
        capture_response(response)
        assert response.status_code == 201, f"Expected 201, got {response.status_code}"
        data = response.json()
        assert data['title'] == new_post['title']
        assert data['body'] == new_post['body']
        assert data['userId'] == new_post['userId']
        assert 'id' in data
        logger.info(f"Post creado (simulado) con id {data['id']}")

    def test_delete_post(self, api_client, logger, capture_response):
        """
        Verifica que DELETE /posts/{id} devuelve 200 (simulación).
        No se verifica la eliminación real porque JSONPlaceholder no persiste.
        """
        logger.info("Ejecutando test: test_delete_post")
        post_id = 1
        response = api_client.delete_post(post_id)
        capture_response(response)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        logger.info(f"Post {post_id} eliminado (simulado) correctamente")

    def test_get_nonexistent_post(self, api_client, logger, capture_response):
        """Verifica que GET de un ID inexistente retorne 404."""
        logger.info("Ejecutando test: test_get_nonexistent_post")
        response = api_client.get_post(99999)
        capture_response(response)
        assert response.status_code == 404, f"Expected 404, got {response.status_code}"
        logger.info("Comportamiento esperado (404) para recurso inexistente")
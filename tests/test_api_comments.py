"""
Pruebas para el endpoint /comments de JSONPlaceholder.
"""
import pytest

class TestCommentsAPI:
    """Conjunto de pruebas para el recurso Comments"""

    def test_get_comments(self, api_client, logger, capture_response):
        """Verifica que GET /comments devuelva una lista de comentarios."""
        logger.info("Obteniendo comentarios")
        response = api_client.get_comments()
        capture_response(response)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        logger.info(f"Obtenidos {len(data)} comentarios")

    def test_get_comment_by_id(self, api_client, logger, capture_response):
        """Verifica que GET /comments/{id} devuelva el comentario correcto."""
        comment_id = 1
        response = api_client.get_comment(comment_id)
        capture_response(response)
        assert response.status_code == 200
        data = response.json()
        assert data['id'] == comment_id
        assert 'name' in data
        assert 'email' in data
        assert 'body' in data
        logger.info(f"Comentario {comment_id} obtenido correctamente")

    def test_get_comments_filter_by_post(self, api_client, logger, capture_response):
        """Verifica que GET /comments?postId=1 filtre correctamente."""
        post_id = 1
        response = api_client.get_comments(params={"postId": post_id})
        capture_response(response)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        # Todos los comentarios deben tener postId = 1
        assert all(comment.get('postId') == post_id for comment in data), "Filtro postId no funciona"
        logger.info(f"Obtenidos {len(data)} comentarios para el post {post_id}")
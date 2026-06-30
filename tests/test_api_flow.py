"""
Pruebas que encadenan peticiones: crear, obtener y eliminar un recurso.
Adaptado al comportamiento de JSONPlaceholder (no persiste realmente).
"""
import pytest

class TestAPIFlow:
    """Flujo de pruebas encadenadas"""

    def test_create_and_get_post(self, api_client, logger, capture_response):
        """
        Crea un post, intenta obtenerlo (puede devolver 404) y luego elimina.
        Demuestra encadenamiento de peticiones y manejo de respuestas esperadas.
        """
        logger.info("=== INICIO FLUJO: Crear, Obtener, Eliminar ===")

        # 1. Crear
        logger.info("Paso 1: Crear un nuevo post")
        new_post = {
            "title": "Flow test title",
            "body": "Contenido del flow",
            "userId": 1
        }
        create_resp = api_client.create_post(new_post)
        capture_response(create_resp)
        assert create_resp.status_code == 201, "Fallo al crear el post"
        post_data = create_resp.json()
        post_id = post_data['id']
        logger.info(f"Post creado (simulado) con id {post_id}")

        # 2. Obtener (puede ser 200 o 404 según la API)
        logger.info(f"Paso 2: Obtener el post con id {post_id}")
        get_resp = api_client.get_post(post_id)
        capture_response(get_resp)
        # JSONPlaceholder no persiste, así que esperamos 200 o 404
        assert get_resp.status_code in (200, 404), f"Esperaba 200 o 404, obtuve {get_resp.status_code}"
        if get_resp.status_code == 200:
            data = get_resp.json()
            assert data.get('title') == new_post['title'], "Título no coincide"
            assert data.get('body') == new_post['body'], "Cuerpo no coincide"
            logger.info("Post obtenido correctamente (existía)")
        else:
            logger.info("El recurso no se encontró (comportamiento esperado de la API fake)")

        # 3. Eliminar (siempre simula éxito)
        logger.info(f"Paso 3: Eliminar el post {post_id}")
        del_resp = api_client.delete_post(post_id)
        capture_response(del_resp)
        assert del_resp.status_code == 200, "Fallo al eliminar el post"
        logger.info("Post eliminado (simulado) correctamente")
        logger.info("=== FLUJO COMPLETADO CON ÉXITO ===")
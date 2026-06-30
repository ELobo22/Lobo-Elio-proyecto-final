"""
Cliente específico para la API JSONPlaceholder.
Define métodos para interactuar con los endpoints.
"""
from .base_page import BaseAPI

class JSONPlaceholderAPI(BaseAPI):
    """Page Object para la API JSONPlaceholder (https://jsonplaceholder.typicode.com)"""

    def __init__(self):
        super().__init__("https://jsonplaceholder.typicode.com")

    # ------------------- Endpoints de /posts -------------------
    def get_posts(self, params: dict = None):
        """Obtiene todos los posts."""
        return self.get("posts", params=params)

    def get_post(self, post_id: int):
        """Obtiene un post específico por ID."""
        return self.get(f"posts/{post_id}")

    def create_post(self, data: dict):
        """Crea un nuevo post."""
        return self.post("posts", json=data)

    def update_post(self, post_id: int, data: dict):
        """Actualiza un post existente."""
        return self.put(f"posts/{post_id}", json=data)

    def delete_post(self, post_id: int):
        """Elimina un post por ID."""
        return self.delete(f"posts/{post_id}")

    # ------------------- Endpoints de /comments -------------------
    def get_comments(self, params: dict = None):
        """Obtiene todos los comentarios."""
        return self.get("comments", params=params)

    def get_comment(self, comment_id: int):
        """Obtiene un comentario específico por ID."""
        return self.get(f"comments/{comment_id}")
    
    
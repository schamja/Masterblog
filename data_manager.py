import json


class DataManager:
    def __init__(self, file_path='posts.json'):
        self.file_path = file_path

    def _load_data(self):
        """Hilfsmethode: Lädt die gesamte Liste aus der JSON-Datei."""
        try:
            with open(self.file_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_data(self, posts):
        """Hilfsmethode: Speichert die Liste in die JSON-Datei."""
        with open(self.file_path, 'w') as f:
            json.dump(posts, f, indent=4)

    def get_posts(self):
        """Gibt alle Blogposts aus der JSON-Datei zurück."""
        return self._load_data()

    def add_post(self, author, title, content):
        """Erstellt einen neuen Post mit einer eindeutigen ID."""
        posts = self._load_data()

        # ID generieren
        new_id = max([p['id'] for p in posts], default=0) + 1

        # Das Dictionary korrekt erstellen
        new_post = {
            "id": new_id,
            "author": author,
            "title": title,
            "content": content,
            "likes": 0  # Startwert für Likes
        }

        posts.append(new_post)
        self._save_data(posts)  # Nutze die vorhandene Hilfsmethode
        return new_post

    def fetch_post_by_id(self, post_id):
        posts = self._load_data()
        return next((p for p in posts if p['id'] == post_id), None)

    def delete_post(self, post_id):
        posts = self._load_data()
        posts = [p for p in posts if p['id'] != post_id]
        self._save_data(posts)

    def update_post(self, post_id, author, title, content):
        """Überschreibt die Daten eines bestehenden Posts."""
        posts = self._load_data()
        for p in posts:
            if p['id'] == post_id:
                p['author'] = author
                p['title'] = title
                p['content'] = content
                break
        self._save_data(posts)

    def like_post(self, post_id):
        posts = self._load_data()
        for post in posts:
            if post['id'] == post_id:
                # Erhöhe den Wert um eins
                post['likes'] = post.get('likes', 0) + 1
                break
        self._save_data(posts)
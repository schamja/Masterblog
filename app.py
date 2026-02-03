from flask import Flask, request, render_template, redirect, url_for
from data_manager import DataManager
app = Flask(__name__)

data_manager = DataManager('posts.json')

@app.route('/')
def index():
    all_posts = data_manager.get_posts()
    return render_template('index.html', posts=all_posts) # Zeigt die Liste


@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        # Daten aus dem Formular ziehen
        author = request.form.get('author')
        title = request.form.get('title')
        content = request.form.get('content')

        # Die neue Methode nutzen!
        data_manager.add_post(author, title, content)

        return redirect(url_for('index'))

        # WICHTIG: Hier muss 'add.html' stehen, nicht 'index.html'!
    return render_template('add.html')  # Zeigt das Formular


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    # Post aus dem DataManager holen
    post = data_manager.fetch_post_by_id(post_id)

    if post is None:
        return "Post nicht gefunden", 404

    if request.method == 'POST':
        # Neue Daten aus dem Formular auslesen
        author = request.form.get('author')
        title = request.form.get('title')
        content = request.form.get('content')

        # Die Daten im DataManager aktualisieren
        data_manager.update_post(post_id, author, title, content)

        return redirect(url_for('index'))

    # Bei GET: Das Formular mit den alten Daten anzeigen
    return render_template('update.html', post=post)



@app.route('/delete/<int:post_id>')
def delete(post_id):
    data_manager.delete_post(post_id)
    return redirect(url_for('index'))


@app.route('/like/<int:post_id>')
def like(post_id):
    # Den Like im DataManager registrieren
    data_manager.like_post(post_id)
    # Zurück zur Startseite
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001, debug=True)
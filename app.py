from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

POSTS_FILE = 'posts.json'

def load_posts():
    if not os.path.exists(POSTS_FILE):
        return []
    with open(POSTS_FILE, 'r') as f:
        return json.load(f)

def save_posts(posts):
    with open(POSTS_FILE, 'w') as f:
        json.dump(posts, f, indent=4)

def get_post_by_id(post_id, posts):
    for post in posts:
        if post['id'] == post_id:
            return post

@app.route('/')
def index():
    blog_posts = load_posts()
    return render_template('index.html', posts=blog_posts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        posts = load_posts()
        new_id = max((post['id'] for post in posts), default=0) + 1

        new_post = {
            'id': new_id,
            'author': request.form.get('author'),
            'title': request.form.get('title'),
            'content': request.form.get('content')
        }

        posts.append(new_post)
        save_posts(posts)
        return redirect(url_for('index'))

    return render_template('add.html')

@app.route('/delete/<int:post_id>')
def delete(post_id):
    posts = load_posts()
    posts = [post for post in posts if post['id'] != post_id]
    save_posts(posts)
    return redirect(url_for('index'))

@app.route("/update/<int:post_id>", methods=['GET', 'POST'])
def update(post_id):
    posts = load_posts()
    post = get_post_by_id(post_id, posts)
    if request.method == 'POST':
        author = request.form.get('author')
        title = request.form.get('title')
        content = request.form.get('content')
        post['author'] = author
        post['title'] = title
        post['content'] = content
        save_posts(posts)
        return redirect("/")

    return render_template('update.html', post=post)

@app.route('/like/<int:post_id>')
def like(post_id):
    posts = load_posts()

    # Find the post with the given ID
    post = next((p for p in posts if p['id'] == post_id), None)
    if post is None:
        return "Post not found", 404

    # Increment likes
    post['likes'] = post.get('likes', 0) + 1

    save_posts(posts)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)

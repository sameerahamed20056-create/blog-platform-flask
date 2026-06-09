from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Blog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    posts = Blog.query.all()
    return render_template('index.html', posts=posts)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']

        new_post = Blog(title=title, content=content)

        db.session.add(new_post)
        db.session.commit()

        return redirect('/')

    return render_template('create.html')

@app.route('/delete/<int:id>')
def delete(id):
    post = Blog.query.get_or_404(id)

    db.session.delete(post)
    db.session.commit()

    return redirect('/')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    edits = Blog.query.get_or_404(id)

    if request.method == 'POST':

        edits.title = request.form['title']
        edits.content = request.form['content']      

        db.session.commit()
        
        return redirect("/")


    return render_template('edit.html', edit=edits)
    
    
if __name__ == '__main__':
    app.run(debug=True)
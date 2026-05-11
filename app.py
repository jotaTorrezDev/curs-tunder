from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)

class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)

# Seu código Flask existente...

# Rotas
@app.route('/')
def index():
    items = Item.query.all()
    return render_template('index.html', items=items)

# Seu código Flask existente...

if __name__ == '__main__':
    db.create_all()
    app.run(debug=True)

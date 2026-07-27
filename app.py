import os
from flask import Flask
from flask_migrate import Migrate
from models import db

app = Flask(__name__)

# Configure SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
migrate = Migrate(app, db)  # <--- THIS ENABLES THE 'flask db' COMMAND

if __name__ == '__main__':
    app.run(port=5555, debug=True)
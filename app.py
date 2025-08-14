from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, User
from datetime import datetime
import os

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'supersecretkey'

    db.init_app(app)

    @app.before_request
    def create_tables_if_needed():
        db.create_all()

    @app.route('/')
    def index():
        users = User.query.all()
        return render_template('index.html', users=users)

    @app.route('/create', methods=['GET', 'POST'])
    def create_user():
        if request.method == 'POST':
            name = request.form['name']
            email = request.form['email']
            password = request.form['password']
            new_user = User(name=name, email=email, password=password, joined_on=datetime.utcnow())
            db.session.add(new_user)
            db.session.commit()
            flash('User created successfully!', 'success')
            return redirect(url_for('index'))
        return render_template('create_user.html')

    @app.route('/update/<int:id>', methods=['GET', 'POST'])
    def update_user(id):
        user = User.query.get_or_404(id)
        if request.method == 'POST':
            user.name = request.form['name']
            user.email = request.form['email']
            user.password = request.form['password']
            db.session.commit()
            flash('User updated successfully!', 'info')
            return redirect(url_for('index'))
        return render_template('update_user.html', user=user)

    @app.route('/delete/<int:id>')
    def delete_user(id):
        user = User.query.get_or_404(id)
        db.session.delete(user)
        db.session.commit()
        flash('User deleted successfully!', 'warning')
        return redirect(url_for('index'))

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)

from app import app
from flask import render_template, session, flash, redirect, url_for
from app.models.user import User, Transaction

@app.route('/dashboard')
def dashboard():
     # Retrieve user_id from session
     user_id = session.get('user_id')


     if user_id:
          # Retrieve the user from the db using the user_id
          user = User.query.get(user_id)
          if not user:
               session.pop('user_id', None)
               flash('Your session expired. Please log in again.', 'warning')
               return redirect(url_for('login'))

          transactions = (
               Transaction.query.filter_by(user_id=user_id)
               .order_by(Transaction.timestamp.desc())
               .limit(5)
               .all()
          )
          return render_template('user/index.html', user=user, transactions=transactions)
     else:
          flash('You need to log in first to access your dashboard', 'danger')
          return redirect(url_for('login'))


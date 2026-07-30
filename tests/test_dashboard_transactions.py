import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import app, db
from app.models.user import User, Transaction


def test_dashboard_shows_recent_transactions():
    with app.app_context():
        db.drop_all()
        db.create_all()

        user = User(
            full_name='Test User',
            email='test@example.com',
            password='secret',
            card_number='1234567890123456',
            balance=10000.0,
        )
        db.session.add(user)
        db.session.commit()

        transaction = Transaction(
            user_id=user.id,
            recipient_name='Recipient Name',
            recipient_card_number='9999888877776666',
            amount=2500.0,
            type='Debit',
        )
        db.session.add(transaction)
        db.session.commit()

    with app.test_client() as client:
        with client.session_transaction() as session:
            session['user_id'] = user.id

        response = client.get('/dashboard')

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert 'Recent Activity' in html
    assert 'Debit' in html
    assert '2,500.00' in html

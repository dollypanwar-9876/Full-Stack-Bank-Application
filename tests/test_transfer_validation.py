import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import app, db
from app.models.user import User


class TransferValidationTest(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app = app
        self.client = self.app.test_client()

        with self.app.app_context():
            db.drop_all()
            db.create_all()

            sender = User(
                full_name='Sender User',
                email='sender@example.com',
                password='secret',
                card_number='1234567890123456',
                balance=10000.0,
            )
            recipient = User(
                full_name='Recipient User',
                email='recipient@example.com',
                password='secret',
                card_number='6543210987654321',
                balance=5000.0,
            )
            db.session.add_all([sender, recipient])
            db.session.commit()
            db.session.refresh(sender)
            db.session.refresh(recipient)
            self.sender = sender
            self.recipient = recipient

    def test_transfer_accepts_formatted_card_number(self):
        with self.client.session_transaction() as session:
            session['user_id'] = self.sender.id

        response = self.client.post('/transfer', data={
            'card_name': 'Recipient User',
            'card_number': '6543-2109-8765-4321',
            'amount': '1000',
        }, follow_redirects=False)

        self.assertEqual(response.status_code, 302)
        self.assertIn('/success/', response.headers['Location'])

    def test_transfer_accepts_comma_formatted_amount(self):
        with self.client.session_transaction() as session:
            session['user_id'] = self.sender.id

        response = self.client.post('/transfer', data={
            'card_name': 'Recipient User',
            'card_number': '6543-2109-8765-4321',
            'amount': '2,500.00',
        }, follow_redirects=False)

        self.assertEqual(response.status_code, 302)
        self.assertIn('/success/', response.headers['Location'])


if __name__ == '__main__':
    unittest.main()

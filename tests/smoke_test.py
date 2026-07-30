import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import app

with app.test_client() as client:
    response = client.get('/')
    print('status_code=', response.status_code)

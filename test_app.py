import unittest
import requests
from lb7 import app, socketio, CurrencyObserver, Client

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.socketio = socketio
        self.currency_observer = CurrencyObserver()

    def test_index(self):
        with self.app.test_client() as c:
            response = c.get('/')
            self.assertEqual(response.status_code, 200)

    def test_currency_observer(self):
        client = Client('test_sid')
        self.currency_observer.register(client, 'USD')
        self.assertIn(client.sid, self.currency_observer.observers)
        self.currency_observer.unregister(client)
        self.assertNotIn(client.sid, self.currency_observer.observers)

    def test_client(self):
        client = Client('test_sid')
        client.update({'currency_code': 'USD', 'current_rate': 1.0, 'previous_rate': 0.9})
        self.assertEqual(client.sid, 'test_sid')

    def test_get_currency_rates(self):
        response = requests.get('https://www.cbr-xml-daily.ru/daily_json.js')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
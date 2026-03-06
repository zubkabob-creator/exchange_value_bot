import requests
import json
from config import keys

class APIException(Exception):
    pass

class ValueConverter:
    @staticmethod
    def get_price(base: str, quote: str, amount: str):

        if base == quote:
            raise APIException('Невозможно перевести одинаковые валюты {base}.')
        
        try:
            base_ticker = keys[base]
            quote_ticker = keys[quote]
        except KeyError:
            raise APIException(f'Не удалось обработать валюту {base} или {quote}.')
        
        try:
            amount = float(amount)
        except ValueError:
            raise APIException(f'Не удалось обработать количество {amount}.')

        r = requests.get(f'https://v6.exchangerate-api.com/v6/475b51e8819ada9d7aea96ae/pair/{base_ticker}/{quote_ticker}/{amount}')
        data = r.json()
        
        return data['conversion_result']
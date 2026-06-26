
import requests

from pprint import pprint

url = 'https://dictionary.yandex.net/api/v1/dicservice.json/lookup'
token = 'YANDEX_API_KEY'

def translate_word(word):
    params = {
        'key': token,
        'lang': 'ru-en',
        'text': word
    }
    response = requests.get(url, params=params)
    trans_word = response.json()['def'][0]['tr'][0]['text']
    # ваш код здесь

    return trans_word

if __name__ == '__main__':
    word = 'машина'
    assert translate_word(word) == 'car'
    print(f'Слово {word} переаодится как {translate_word(word)}')
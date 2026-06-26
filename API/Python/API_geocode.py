
import requests  # Для HTTP-запросов
import time      # Для функции sleep
from pprint import pprint
# Список популярных городов Великобритании
POPULAR_UK_CITIES = ['Leeds','London','Liverpool',] # Заполните список городами Великобритании

# Ключ доступа к API
API_KEY = "6a2654f6d6868852537990rjufdc77a"
'Здесь ваш ключ, который Вы получите после регистрации'


def find_uk_city(coordinates: list) -> str:
    """Ваш код здесь"""
    url = "https://geocode.maps.co/reverse"
    for latitude, longitude in coordinates:
        params = {
            'api_key': API_KEY,
            'lat': latitude,
            'lon': longitude
        }
    response = requests.get(url, params=params)
    data = response.json()
    cite = data['address']['city']

    # pprint(response.json())
    # pprint(response.status_code)
    # pprint(response.text)
    pprint(cite)
    return cite

if __name__ == '__main__':
    _coordinates = [
        ('55.7514952', '37.618153095505875'),  # Москва
        ('52.3727598', '4.8936041'),  # Амстердам
        ('53.4071991', '-2.99168')  # Ливерпуль
    ]
    find_uk_city(_coordinates)
    assert find_uk_city(_coordinates) == 'Liverpool'
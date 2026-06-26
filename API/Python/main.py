
from pprint import pprint
import requests

url = 'https://netology.ru/'

response = requests.get(url)

# pprint(response.status_code)
# pprint(response.headers.get('Content-Type'))
pprint(response.text [:500])

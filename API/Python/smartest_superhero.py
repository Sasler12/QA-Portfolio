

import requests

url = 'https://akabab.github.io/superhero-api/api'
def get_the_smartest_superhero(superheros):
   the_smartest_superhero = ''

   response = requests.get(f'{url}/all.json')
   heroes = response.json()

   list_heroes = []
   for hero in heroes:
       if hero['id'] in superheros:
           list_heroes.append(hero)

   max_intelligence = 0
   for hero in list_heroes:
       if hero["powerstats"]['intelligence'] > max_intelligence:
           the_smartest_superhero = hero["name"]
           max_intelligence = hero["powerstats"]['intelligence']

   return the_smartest_superhero
print(get_the_smartest_superhero([1,44,23]))
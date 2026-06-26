from urllib import response
import requests

url = 'https://akabab.github.io/superhero-api/api'
def get_the_smartest_superhero() -> str:
    the_smartest_superhero = ''

    response = requests.get(f'{url}/all.json')
    heroes = response.json()

    heroes_for_check = ['Hulk' ,'Captain America' ,'Thanos']
    finish_herous = []
    for hero in heroes:
        if hero['name'] in heroes_for_check:
            finish_herous.append(hero)

    max_intelligence = 0
    for hero in finish_herous:
        if hero['powerstats']['intelligence'] > max_intelligence:
            max_intelligence = hero['powerstats']['intelligence']
            the_smartest_superhero = hero['name']
    return the_smartest_superhero

print(get_the_smartest_superhero())
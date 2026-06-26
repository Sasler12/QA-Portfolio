from pprint import pprint

with open("Files/recipes.txt", encoding='utf-8') as f:
    lines = f.readlines()

index = 0
cook_book = {}

while index < len(lines):
    if lines[index].strip() == '':
        index += 1
        continue

    dish_name = lines[index].strip()
    index += 1

    ingredients_count = int(lines[index].strip())
    index += 1

    ingredients = []

    for _ in range(ingredients_count):
        ingredient_name, quantity, measure =(
            lines[index].strip().split(' | ')
        )

        ingredient = {
            'ingredient_name': ingredient_name,
            'quantity': int(quantity),
            'measure': measure,
        }

        ingredients.append(ingredient)
        index += 1

        cook_book[dish_name] = ingredients

def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}

    for dish in dishes:
        for ingredient in cook_book[dish]:
            ingredient_name = ingredient['ingredient_name']
            quantity  = ingredient['quantity'] * person_count
            measure = ingredient['measure']

            if ingredient_name in shop_list:
                shop_list[ingredient_name]['quantity'] += quantity
            else:
                shop_list[ingredient_name] = {
                    'measure': measure,
                    'quantity': quantity,
                }

    return shop_list


dishes = ['Запеченный картофель', 'Омлет']
person_count = 2
pprint(get_shop_list_by_dishes(dishes, person_count), sort_dicts=False)
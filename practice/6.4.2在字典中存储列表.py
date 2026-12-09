pizza = {
    'crust': 'thick',
    'toppings': ['mushrooms', 'extra chesse'],
}
print(f"You ordered a {pizza['crust']}-crust pizza "
"with the folling toppings:")
for topping in pizza['toppings']:
    print(f"\t{topping}")
favorite_languages = {
    'jen': ['python', 'ruby'],
    'sarah': ['c'],
    'edeard':['rust', 'go'],
    'phil': ['python', 'haskell'],
}
for name,languages in favorite_languages.items():
    print(f"\n{name.title()}'s favorite language are:")
    for language in languages:
        print(f"\t{language.title()}")

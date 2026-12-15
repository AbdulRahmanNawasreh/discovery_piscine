#!/usr/bin/env python3

def famous_births(births_dictionary):
    sorted_list = sorted(births_dictionary.items(),
                               key=lambda item: int(item[1]["date_of_birth"]))
    for name in sorted_list:
        print(f"{name[1]["name"]} is a great scientist born in {name[1]["date_of_birth"]}")

women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}
famous_births(women_scientists)

#!/usr/bin/env python3

def array_of_names(names):
    names_list = []
    for name in names:
        full_name = f"{name.capitalize()} {names[name].capitalize()}"
        names_list.append(full_name)
    return names_list

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}
print(array_of_names(persons))

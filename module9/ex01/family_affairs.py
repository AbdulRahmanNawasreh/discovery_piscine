#!/usr/bin/env python3

def find_the_redheads(family_dictionary):
    l = list(filter(lambda x: x[1] == "red", family_dictionary.items()))
    family_list = []
    for member in l:
        family_list.append(member[0])
    return family_list

dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}
print(find_the_redheads(dupont_family))

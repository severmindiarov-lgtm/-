# Здесь пишете имена людей.
peoples = ['people 1', 'people 2', 'people 3', 'people 4']

# Индексы людей, которые заплатили вам.
payed = [0, 1]

# Индексы людей, которые не заплатили вам.
not_payed = [2, 3]

print('Скинули:')
for index, element in enumerate(payed):
    if index == len(payed) - 1:
        print(peoples[element] + '.')
    else:
        print(peoples[element], end=', ')

print('\nНе скинули')
for index, element in enumerate(not_payed):
    if index == len(not_payed) - 1:
        print(peoples[element] + '.')
    else:
        print(peoples[element], end=', ')

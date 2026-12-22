"""Тестовые данные."""
BUN_NAME = 'black bun'
BUN_PRICE = 100
SAUCE_NAME = 'hot sauce'
SAUCE_PRICE = 50
FILLING_NAME = 'cutlet'
FILLING_PRICE = 70.5

RECEIPT_WITH_INGREDIENTS = (
    '(==== black bun ====)\n'
    '= sauce hot sauce =\n'
    '= filling cutlet =\n'
    '(==== black bun ====)\n'
    '\n'
    'Price: 320.5'
)
RECEIPT_WITHOUT_INGREDIENTS = (
    '(==== black bun ====)\n'
    '(==== black bun ====)\n'
    '\n'
    'Price: 200'
)
# Чек, который печатает main() из praktikum.py
MAIN_RECEIPT = (
    '(==== black bun ====)\n'
    '= sauce sour cream =\n'
    '= filling cutlet =\n'
    '= filling dinosaur =\n'
    '(==== black bun ====)\n'
    '\n'
    'Price: 700\n'
)

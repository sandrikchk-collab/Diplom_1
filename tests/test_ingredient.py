import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


@pytest.mark.parametrize('ingredient_type, name, price', [
    (INGREDIENT_TYPE_SAUCE, 'hot sauce', 100),
    (INGREDIENT_TYPE_FILLING, 'cutlet', 70.5),
])
class TestIngredient:

    def test_get_type_returns_type(self, ingredient_type, name, price):
        assert Ingredient(ingredient_type, name, price).get_type() == ingredient_type

    def test_get_name_returns_name(self, ingredient_type, name, price):
        assert Ingredient(ingredient_type, name, price).get_name() == name

    def test_get_price_returns_price(self, ingredient_type, name, price):
        assert Ingredient(ingredient_type, name, price).get_price() == price

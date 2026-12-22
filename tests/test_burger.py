from unittest.mock import Mock

import pytest

from data import RECEIPT_WITH_INGREDIENTS, RECEIPT_WITHOUT_INGREDIENTS
from praktikum.ingredient import Ingredient


class TestBurger:

    def test_new_burger_has_no_bun(self, burger):
        assert burger.bun is None

    def test_new_burger_has_no_ingredients(self, burger):
        assert burger.ingredients == []

    def test_set_buns_saves_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        assert burger.bun is mock_bun

    def test_add_ingredient_appends_to_end(self, burger, mock_sauce, mock_filling):
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        assert burger.ingredients == [mock_sauce, mock_filling]

    @pytest.mark.parametrize('index, expected', [
        (0, ['second', 'third']),
        (1, ['first', 'third']),
        (2, ['first', 'second']),
    ])
    def test_remove_ingredient_deletes_only_chosen(self, burger, index, expected):
        burger.ingredients = ['first', 'second', 'third']

        burger.remove_ingredient(index)

        assert burger.ingredients == expected

    def test_remove_ingredient_with_wrong_index_raises_error(self, burger):
        with pytest.raises(IndexError):
            burger.remove_ingredient(0)

    @pytest.mark.parametrize('index, new_index, expected', [
        (0, 2, ['second', 'third', 'first']),
        (2, 0, ['third', 'first', 'second']),
        (0, 1, ['second', 'first', 'third']),
        (1, 1, ['first', 'second', 'third']),
    ])
    def test_move_ingredient_changes_order(self, burger, index, new_index, expected):
        burger.ingredients = ['first', 'second', 'third']

        burger.move_ingredient(index, new_index)

        assert burger.ingredients == expected

    @pytest.mark.parametrize('bun_price, ingredient_prices, expected', [
        (100, [], 200),
        (100, [50], 250),
        (100, [50, 70.5], 320.5),
        (0, [10, 20, 30], 60),
    ])
    def test_get_price_sums_two_buns_and_ingredients(self, burger, mock_bun, bun_price, ingredient_prices, expected):
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)
        for price in ingredient_prices:
            burger.add_ingredient(Mock(spec=Ingredient, get_price=Mock(return_value=price)))

        assert burger.get_price() == expected

    def test_get_receipt_with_ingredients(self, burger, mock_bun, mock_sauce, mock_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        assert burger.get_receipt() == RECEIPT_WITH_INGREDIENTS

    def test_get_receipt_without_ingredients(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        assert burger.get_receipt() == RECEIPT_WITHOUT_INGREDIENTS

import pytest

from praktikum.bun import Bun


class TestBun:

    @pytest.mark.parametrize('name', ['black bun', 'Булка', ''])
    def test_get_name_returns_name(self, name):
        assert Bun(name, 100).get_name() == name

    @pytest.mark.parametrize('price', [0, 100, 99.9])
    def test_get_price_returns_price(self, price):
        assert Bun('black bun', price).get_price() == price

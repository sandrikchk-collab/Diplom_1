from praktikum.database import Database


class TestDatabase:

    def test_available_buns_returns_all_buns(self):
        buns = [(bun.get_name(), bun.get_price()) for bun in Database().available_buns()]

        assert buns == [('black bun', 100), ('white bun', 200), ('red bun', 300)]

    def test_available_ingredients_returns_all_ingredients(self):
        ingredients = [
            (item.get_type(), item.get_name(), item.get_price())
            for item in Database().available_ingredients()
        ]

        assert ingredients == [
            ('SAUCE', 'hot sauce', 100),
            ('SAUCE', 'sour cream', 200),
            ('SAUCE', 'chili sauce', 300),
            ('FILLING', 'cutlet', 100),
            ('FILLING', 'dinosaur', 200),
            ('FILLING', 'sausage', 300),
        ]

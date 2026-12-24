from data import MAIN_RECEIPT
from praktikum.praktikum import main


class TestPraktikum:

    def test_main_prints_receipt(self, capsys):
        main()

        assert capsys.readouterr().out == MAIN_RECEIPT

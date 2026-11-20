import unittest
from lab6 import GetMoney

class AddTest(unittest.TestCase):
    def test_valute(self):
        self.assertEqual(GetMoney("USD"), [{'Наименование валюты': 'Доллар США', 'Номинал': 1, 'Значение': 81.929}])
    def test_mult_valutes(self):
        self.assertEqual(GetMoney("KZT", "USD", "EUR"), [{'Наименование валюты': 'Тенге', 'Номинал': 100, 'Значение': 18.4458}, {'Наименование валюты': 'Доллар США', 'Номинал': 1, 'Значение': 81.929}, {'Наименование валюты': 'Евро', 'Номинал': 1, 'Значение': 89.8597}])
    def test_gibberish(self):
        self.assertEqual(GetMoney("AAAAAAAA"), [])
    def test_mult_gibberish(self):
        self.assertEqual(GetMoney("AAAAAAAA", "BBBBBBBB", "UST"), [])
    def test_number(self):
        self.assertEqual(GetMoney(0), [])
    def test_empty(self):
        self.assertEqual(GetMoney(), [])

if __name__ == '__main__':
    unittest.main()
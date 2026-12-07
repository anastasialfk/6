"""Работа с файлом currency.xml (класс)."""
from xml.dom import minidom


class CurrencyReader:
    """Читает курсы валют из xml-файла."""

    def __init__(self, path="currency.xml"):
        self.path = path
        self.valutes = []

    def load(self):
        """Парсит файл и сохраняет все теги <Valute>."""
        document = minidom.parse(self.path)
        self.valutes = document.getElementsByTagName("Valute")

    def _get_text(self, valute, tag):
        return valute.getElementsByTagName(tag)[0].firstChild.data

    def get_name_charcode(self):
        """Вариант 10: словарь "Name - CharCode"."""
        result = {}
        for valute in self.valutes:
            name = self._get_text(valute, "Name")
            code = self._get_text(valute, "CharCode")
            result[name] = code
        return result
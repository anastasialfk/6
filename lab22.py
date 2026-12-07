import csv
import random
import re

TITLE_MAX_LEN = 30  # длина названия для задания 1


class Book:
    """Одна запись из файла: название, автор, год."""

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.author}. {self.title} - {self.year}"


class BookLibrary:
    """Список книг, загруженный из csv-файла, и операции над ним."""

    def __init__(self, path):
        self.path = path
        self.books = []
        # ограничение на выдачу по варианту 10:
        # books.csv - от 2018 года, books-en.csv - от 2000 года
        if "-en" in path:
            self.min_year = 2000
        else:
            self.min_year = 2018

    def load(self):
        """Читает файл и заполняет список self.books."""
        rows = self._read_rows()
        header = [h.strip().lower() for h in rows[0]]

        title_i = self._find_column(header, ["название", "title"])
        author_i = self._find_column(header, ["автор", "author"])
        year_i = self._find_column(header, ["год", "дата", "year", "date"])

        for row in rows[1:]:
            if len(row) <= max(title_i, author_i, year_i):
                continue  # пропускаем битые строки
            year = self._get_year(row[year_i])
            self.books.append(Book(row[title_i].strip(), row[author_i].strip(), year))

    def _read_rows(self):
        # файл может быть в utf-8 или в cp1251
        for encoding in ("utf-8-sig", "cp1251"):
            try:
                with open(self.path, encoding=encoding, newline="") as f:
                    first_line = f.readline()
                    delimiter = ";" if ";" in first_line else ","
                    f.seek(0)
                    return list(csv.reader(f, delimiter=delimiter))
            except UnicodeDecodeError:
                continue
        raise ValueError("Не удалось прочитать файл " + self.path)

    def _find_column(self, header, words):
        for i, name in enumerate(header):
            for word in words:
                if word in name:
                    return i
        raise ValueError(f"В заголовке {header} нет колонки {words}")

    def _get_year(self, text):
        # из строки (например "2019" или "12.05.2019") достаём 4 цифры года
        match = re.search(r"\d{4}", text)
        if match:
            return int(match.group())
        return 0

    # 1. Количество записей с названием длиннее 30 символов
    def count_long_titles(self):
        count = 0
        for book in self.books:
            if len(book.title) > TITLE_MAX_LEN:
                count += 1
        return count

    # 2. Поиск по автору (только книги не старше min_year)
    def search_by_author(self, query):
        found = []
        for book in self.books:
            if query.lower() in book.author.lower() and book.year >= self.min_year:
                found.append(book)
        return found

    # 3. Генератор библиографических ссылок
    def save_references(self, filename, count=20):
        chosen = random.sample(self.books, min(count, len(self.books)))
        with open(filename, "w", encoding="utf-8") as f:
            for number, book in enumerate(chosen, 1):
                f.write(f"{number}. {book}\n")
                  return filename
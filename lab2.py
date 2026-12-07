import sys

from csv_app import TITLE_MAX_LEN, BookLibrary
from xml_reader import CurrencyReader


def run_csv(path):
    library = BookLibrary(path)
    library.load()
    print(f"Файл: {path}, загружено записей: {len(library.books)}\n")

    # 1. Количество записей с названием длиннее 30 символов
    n = library.count_long_titles()
    print(f"1) Записей с названием длиннее {TITLE_MAX_LEN} символов: {n}\n")

    # 2. Поиск по автору
    print(f"2) Поиск книги по автору (в выдаче только книги от {library.min_year} года).")
    print("   Пустая строка — завершить поиск.")
    while True:
        query = input("   Автор: ").strip()
        if not query:
            break
        found = library.search_by_author(query)
        if not found:
            print(f"   Ничего не найдено (год >= {library.min_year}).")
            continue
        print(f"   Найдено: {len(found)}")
        for i, book in enumerate(found, 1):
            print(f"   {i}. {book}")
    print()

    # 3. Генератор библиографических ссылок -> references.txt
    out = library.save_references("references.txt")
    print(f"3) 20 библиографических ссылок сохранены в файл {out}\n")


def run_xml(path="currency.xml"):
    reader = CurrencyReader(path)
    reader.load()
    data = reader.get_name_charcode()
    print(f'4) Словарь "Name - CharCode" ({len(data)} валют):')
    for name, code in data.items():
        print(f"   {name} - {code}")


if __name__ == "__main__":
    csv_path = sys.argv[1] if len(sys.argv) > 1 else "books.csv"
    run_csv(csv_path)
    run_xml()
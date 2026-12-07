from task1.py import Employee, SeniorEmployee, Director


def show(employee):
    print(employee)
    print(f"   Премия: {employee.get_bonus():.2f} руб.")
    print(f"   Зарплата: {employee.get_salary():.2f} руб.")
    print(f"   Зарплата / часы: {employee.get_salary_per_hour():.2f} руб./ч")


if __name__ == "__main__":
    # создаём по два объекта каждого класса
    e1 = Employee("Иванов И.И.", 160, 500, 0.1)
    e2 = Employee("Петров П.П.", 120, 450, 0.05)
    s1 = SeniorEmployee("Сидорова А.А.", 160, 800, 0.15, 7)
    s2 = SeniorEmployee("Кузнецов В.В.", 150, 750, 0.1, 10)
    d1 = Director("Смирнов С.С.", 170, 1500, 0.2, 12)
    d2 = Director("Попов Д.Д.", 160, 1400, 0.25, 8)

    print("=== Данные сотрудников ===")
    for person in (e1, s1, d1):
        show(person)
        print()

    print("=== Сложение (суммарная зарплата) ===")
    print(f"Сотрудник + Сотрудник: {e1 + e2:.2f} руб.")
    print(f"Старший + Старший: {s1 + s2:.2f} руб.")
    print(f"Директор + Директор: {d1 + d2:.2f} руб.")

    print("\n=== Проверка на один класс ===")
    try:
        print(e1 + d1)
    except TypeError as error:
        print("Ошибка:", error)

    try:
        print(s1 + 100)
    except TypeError as error:
        print("Ошибка:", error)
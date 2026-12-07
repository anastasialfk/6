class Employee:
    """Обычный сотрудник (базовый класс)."""

    def __init__(self, name, hours, rate, bonus_coef):
        self.name = name              # ФИО
        self.hours = hours            # количество рабочих часов
        self.rate = rate              # ставка (руб. в час)
        self.bonus_coef = bonus_coef  # коэффициент премии

    def get_bonus(self):
        """Метод 1: размер премии = часы * ставка * коэффициент премии."""
        return self.hours * self.rate * self.bonus_coef

    def get_salary(self):
        """Зарплата = оплата за часы + премия."""
        return self.hours * self.rate + self.get_bonus()

    def get_salary_per_hour(self):
        """Метод 2: соотношение зарплаты к рабочим часам."""
        if self.hours == 0:
            return 0
        return self.get_salary() / self.hours

    def __add__(self, other):
        """Сложение: суммарная зарплата двух сотрудников.

        Складывать можно только объекты одного класса.
        """
        if type(self) != type(other):
            raise TypeError("Складывать можно только сотрудников одного класса: "
                            f"{type(self).__name__} и {type(other).__name__}")
        return self.get_salary() + other.get_salary()

    def __str__(self):
        return (f"{type(self).__name__}: {self.name}, часов: {self.hours}, "
                f"ставка: {self.rate}, коэф. премии: {self.bonus_coef}")


class SeniorEmployee(Employee):
    """Старший сотрудник: к премии добавляется надбавка за стаж."""

    def __init__(self, name, hours, rate, bonus_coef, experience):
        super().__init__(name, hours, rate, bonus_coef)
        self.experience = experience  # новое поле: стаж работы (лет)

    def get_bonus(self):
        # обычная премия + 1% от оплаты часов за каждый год стажа
        base_bonus = super().get_bonus()
        extra = self.hours * self.rate * 0.01 * self.experience
        return base_bonus + extra


class Director(Employee):
    """Директор: к премии добавляется доплата за каждого подчинённого."""

    def __init__(self, name, hours, rate, bonus_coef, subordinates):
        super().__init__(name, hours, rate, bonus_coef)
        self.subordinates = subordinates  # новое поле: число подчинённых

    def get_bonus(self):
        # обычная премия + 2000 руб. за каждого подчинённого
        base_bonus = super().get_bonus()
        return base_bonus + 2000 * self.subordinates
"""Классы анкет: Person, Student, Teacher и разбор строки"""

class AnketaError(Exception):
    pass

class Person:
    ROLE = "человек"
    
    def __init__(self, fio, mail, phone):
        self.fio = fio
        self.mail = mail
        self.phone = phone

    @staticmethod
    def clean_fio(raw):
        words = raw.split()
        if len(words) < 2:
            raise AnketaError("в ФИО меньше двух слов")
        return " ".join(w.capitalize() for w in words)

    @staticmethod
    def check_mail(raw):
        mail = raw.strip().lower()
        if mail.count("@") != 1:
            raise AnketaError(f"почта неверная: {mail}")
        local, domain = mail.split("@")
        if not local or not domain or "." not in domain:
            raise AnketaError(f"почта неверная: {mail}")
        if domain.startswith(".") or domain.endswith(".") or ".." in domain:
            raise AnketaError(f"почта неверная: {mail}")
        return mail

    @staticmethod
    def check_phone(raw):
        digits = "".join(ch for ch in raw if ch.isdigit())
        if len(digits) != 11 or digits[0] not in ("7", "8"):
            raise AnketaError(f"телефон неверный: {raw.strip()}")
        return "+7" + digits[1:]

    def role(self):
        return self.ROLE

    def extra(self):
        return "—"

    def masked_phone(self):
        return f"+7 ({self.phone[1:4]}) ***-**-{self.phone[-2:]}"

    def short_fio(self):
        parts = self.fio.split()
        if len(parts) >= 3:
            return f"{parts[0]} {parts[1][0]}.{parts[2][0]}."
        return self.fio

    def __str__(self):
        return f"{self.fio} ({self.role()})"

    def __lt__(self, other):
        return self.fio < other.fio


class Student(Person):
    ROLE = "студент"

    def __init__(self, fio, mail, phone, group):
        super().__init__(fio, mail, phone)
        group = group.strip().lower()
        if not group:
            raise AnketaError("пустая группа")
        self.group = group

    def role(self):
        return self.ROLE

    def extra(self):
        return self.group


class Teacher(Person):
    ROLE = "преподаватель"

    def __init__(self, fio, mail, phone, kafedra):
        super().__init__(fio, mail, phone)
        kafedra = kafedra.strip()
        if not kafedra:
            raise AnketaError("пустая кафедра")
        self.kafedra = kafedra

    def role(self):
        return self.ROLE

    def extra(self):
        return self.kafedra


def parse_line(line):
    parts = line.split(";")
    if len(parts) != 5:
        raise AnketaError(f"полей не пять, а {len(parts)}")

    kind, fio, mail, phone, extra = parts
    kind = kind.strip().lower()

    if kind == "s":
        return Student(fio, mail, phone, extra)
    if kind == "t":
        return Teacher(fio, mail, phone, extra)
    raise AnketaError(f"неизвестный тип: {kind}")

if __name__ == "__main__":
    s = Student("сигалова екатерина", "sigalova@mail.ru", "+7 (921) 111-22-33", "09с35")
    print(s, "|", s.masked_phone(), "|", s.short_fio(), "|", s.extra())

    t = Teacher("петров пётр сергеевич", "petrov@voenmeh.ru", "89217654321", "Кафедра И9")
    print(t, "|", t.masked_phone(), "|", t.short_fio(), "|", t.extra())
"""Точка входа: запуск, печать таблицы и итогов"""

from registry import Registry

INPUT_FILE = "anketa.txt"

FIO_W   = 28
ROLE_W  = 14
EXTRA_W = 15
PHONE_W = 21


def cut(text, width):
    return text if len(text) <= width else text[:width - 1] + "…"


def print_table(people):
    header = (f"{'№':>3}  {'ФИО':<{FIO_W}}{'Роль':<{ROLE_W}}"
              f"{'Группа/кафедра':<{EXTRA_W}}{'Телефон':<{PHONE_W}}")
    print(header)
    print("-" * len(header))
    for i, p in enumerate(sorted(people), 1):
        print(f"{i:>3}  "
              f"{cut(p.fio, FIO_W):<{FIO_W}}"
              f"{p.role():<{ROLE_W}}"
              f"{cut(p.extra(), EXTRA_W):<{EXTRA_W}}"
              f"{p.masked_phone():<{PHONE_W}}")
    print("-" * len(header))


def print_errors(errors):
    print(f"\nОтклонено строк: {len(errors)}")
    for num, line, reason in errors:
        print(f"  строка {num}: {reason}")
        print(f"      {line}")


def print_stats(reg):
    print(f"\nПринято: {len(reg)} | Отклонено: {len(reg.errors)}")

    by_role = reg.stats_by_role()
    if by_role:
        print("\nПо ролям:")
        for role, cnt in sorted(by_role.items()):
            print(f"  {role:<14}{cnt}")

    by_extra = reg.stats_by_extra()
    if by_extra:
        print("\nПо группам:")
        for extra, cnt in sorted(by_extra.items()):
            print(f"  {extra:<14}{cnt}")


def main():
    reg = Registry()
    if not reg.load(INPUT_FILE):
        print(f"Файл '{INPUT_FILE}' не найден")
        return

    print_table(reg.good)
    print_errors(reg.errors)
    print_stats(reg)

    reg.save_ok()
    reg.save_errors()
    print("\nСохранено: ok.txt и errors.txt")


if __name__ == "__main__":
    main()
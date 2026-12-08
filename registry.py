"""Журнал анкет: хранение, загрузка, статистика, сохранение"""

from people import parse_line, AnketaError

ENC        = "utf-8"
OUTPUT_OK  = "ok.txt"
OUTPUT_ERR = "errors.txt"


class Registry:
    def __init__(self):
        self.good = []      
        self.errors = []    

    def add(self, person):
        self.good.append(person)

    def load(self, filename):
        try:
            with open(filename, "r", encoding=ENC) as f:
                lines = f.readlines()
        except FileNotFoundError:
            return False

        self.good.clear()
        self.errors.clear()

        for num, raw in enumerate(lines, 1):
            line = raw.rstrip("\n")
            if not line.strip():
                continue
            try:
                person = parse_line(line)
                self.add(person)
            except AnketaError as e:
                self.errors.append((num, line, str(e)))
        return True

    def stats_by_role(self):
        result = {}
        for p in self.good:
            result[p.role()] = result.get(p.role(), 0) + 1
        return result

    def stats_by_extra(self):
        result = {}
        for p in self.good:
            result[p.extra()] = result.get(p.extra(), 0) + 1
        return result

    def save_ok(self, filename=OUTPUT_OK):
        with open(filename, "w", encoding=ENC) as f:
            for p in sorted(self.good):
                kind = "s" if p.role() == "студент" else "t"
                f.write(f"{kind};{p.fio};{p.mail};{p.phone};{p.extra()}\n")

    def save_errors(self, filename=OUTPUT_ERR):
        with open(filename, "w", encoding=ENC) as f:
            for num, line, reason in self.errors:
                f.write(f"{num};{reason};{line}\n")

    def __len__(self):
        return len(self.good)

if __name__ == "__main__":
    r = Registry()
    r.add(parse_line("s;сигалова екатерина;sigalova@mail.ru;+7 921 111-22-33;09с35"))
    r.add(parse_line("t;петров пётр;petrov@voenmeh.ru;89217654321;Кафедра И9"))
    print("принято:", len(r))
    print("по ролям:", r.stats_by_role())
    print("по группам:", r.stats_by_extra())
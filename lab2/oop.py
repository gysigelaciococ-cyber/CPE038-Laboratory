
records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84),
]


class Student:
    def __init__(self, sid, scores):
        self.sid = sid
        self.scores = scores

    def average(self):
        return sum(self.scores) / len(self.scores)

    def status(self):
        return "PASSED" if self.average() >= 75 else "FAILED"


students = [Student(r[0], list(r[1:])) for r in records]

for s in students:
    print(f"{s.sid} {s.average():.2f} {s.status()}")

class_avg = sum(s.average() for s in students) / len(students)
print(f"Class average: {class_avg:.2f}")

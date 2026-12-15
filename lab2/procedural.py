
records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84),
]


def average(record):
    scores = record[1:]
    return sum(scores) / len(scores)


def summary(records):
    total = 0

    for record in records:
        avg = average(record)
        total += avg

        status = "PASSED" if avg >= 75 else "FAILED"
        print(f"{record[0]} {avg:.2f} {status}")

    print(f"Class average: {total / len(records):.2f}")


summary(records)


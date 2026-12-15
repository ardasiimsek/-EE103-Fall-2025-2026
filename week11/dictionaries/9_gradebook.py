lab = {"Ali": {"quiz": [7, 9, 8], "lab": [10, 9], "final": 72},
       "Ece": {"quiz": [10, 8, 9], "lab": [9, 10], "final": 88},
       "Mert": {"quiz": [5, 6, 7], "lab": [8, 7], "final": 54}}


def student_average(data, name, what):
    scores = data[name][what]
    return sum(scores) / len(scores)


def class_average(data, what):
    all_scores = []
    for name in data:
        all_scores = all_scores + data[name][what]
    return sum(all_scores) / len(all_scores)


def add_student(data, name):
    if name in data:
        print(f"Warning: {name} already exists")
        return
    data[name] = {"quiz": [], "lab": [], "final": None}


def letter_grade(score):
    if score >= 85:
        return 'A'
    elif score >= 70:
        return 'B'
    elif score >= 55:
        return 'C'
    return 'F'


def final_report(data):
    report = {}
    for name in data:
        if data[name]["final"] is None:
            continue
        quiz = student_average(data, name, "quiz") * 10
        lab_avg = student_average(data, name, "lab") * 10
        overall = round(0.3 * quiz + 0.2 * lab_avg + 0.5 * data[name]["final"], 1)
        report[name] = (overall, letter_grade(overall))
    return report


print(lab["Ece"]["quiz"][1])
print(student_average(lab, "Ali", "quiz"))
print(round(class_average(lab, "quiz"), 2))

add_student(lab, "Zeynep")
add_student(lab, "Ali")
print(lab["Zeynep"], lab["Ali"])

print(final_report(lab))

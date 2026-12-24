
subjects = ["maths", "science", "english", "history", "computer"]

name = input("Name: ").title()

def get_marks(subject):
    while True:
        marks = input(f"Marks in {subject}: ")

        if marks.isdigit():
            marks = int(marks)
            if marks >= 0 and marks <= 100:
                return marks
        
        print("Enter a whole number from 0 to 100")

def analyze(sub_marks):
    a = []

    total = 0
    for key, value in sub_marks.items():
        total = total + sub_marks[key]
    a.append(round((total), 1))

    avg = 0
    avg = total / len(sub_marks)
    a.append(round((avg), 1))

    best_sub = ""
    highest = 0
    for key, value in sub_marks.items():
        if highest < sub_marks[key]:
            highest = sub_marks[key]
            best_sub = key
    a.append(best_sub)

    weakest_sub = ""
    lowest = 100
    for key, value in sub_marks.items():
        if sub_marks[key] < lowest:
            lowest = sub_marks[key]
            weakest_sub = key
    a.append(weakest_sub)

    return tuple(a)

def print_report(name, sub_marks, pass_mark=40):
    print(f"--- Report for {name} ---")

    # (345, 69.0, 'computer', 'history')
    t = analyze(sub_marks)
    
    ifpassed = ""
    for key, value in sub_marks.items():
        if value >= pass_mark:
            ifpassed = "PASS"
        else:
            ifpassed = "FAIL"

        print(f"{key}: {value} {ifpassed}")

    print(f"Total: {t[0]}")
    print(f"Average: {t[1]}")
    print(f"Best: {t[2]}")
    print(f"Weakest: {t[3]}")

    if t[1] >= 75:
        grade = 'A'
    elif t[1] >= 60:
        grade = 'B'
    elif t[1] >= 40:
        grade = 'C'
    else:
        grade = "Needs improvement"
    print(f"Grade: {grade}")

    failed = []
    for key, value in sub_marks.items():
        if value < pass_mark:
            failed.append(key)
    if len(failed) == 0:
        print("You passed in all subjects")
    else:
        print(f"You failed in {', '.join(failed)}")

sub_marks = {}
t = ()
def main():
    
    for subject in subjects:
        marks = get_marks(subject)        
        sub_marks[subject] = marks

    # {'maths': 82, 'science': 70, 'english': 65, 'history': 38, 'computer': 90}
    # print(sub_marks)

    print_report(name, sub_marks, pass_mark=40 )

main()




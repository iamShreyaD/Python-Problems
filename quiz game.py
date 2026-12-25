
quiz = [
    ("Which keyword defines a function?", ["def", "func", "define", "fn"], "a"),
    ("Which one is immutable?", ["list", "dict", "tuple", "set"], "c"),
    ("What does len([1, 2, 3]) return?", ["2", "3", "4", "error"], "b"),
    ("Which loop runs while a condition is true?", ["for", "while", "if", "try"], "b"),
]


# print(quiz[2][0][0])
# print(quiz[3][0][0])

def get_choice(options):
    for index, option in enumerate(options):
        print(f"{chr(97+index)}) {option}")

    # print your answer
    answer = input("Your answer: ").strip().lower()
    expected_ans = ['a', 'b', 'c', 'd']
    while answer not in expected_ans:
        print("Choose a, b, c or d")
        answer = input("Your answer: ").strip().lower()

    return answer

def print_summary(name, score, total, wrong, pass_percent=50):
    print(f"--- Result for {name} ---")

    percentage = (score / total) * 100
    print(f"Score: {score}/{total} ({percentage}%)")

    if percentage >= pass_percent:
        print(f"PASSED")
    else:
        print(f"FAILED")
    if len(wrong) == 0:
        print("Perfect score!")
    else:
        print(f"Questions to review: ")
        for i in wrong:
            print(f"- {i}")


def main():
    name = input("Name: ").title()
    score = 0
    wrong = []
    total = len(quiz)
    for i in range(len(quiz)):
        # print que
        print(quiz[i][0])
        # print 4 options
        options = quiz[i][1]
        answer = get_choice(options)
        if answer != quiz[i][2]:
            wrong.append(quiz[i][0])
        else:
            score = score + 1

    print_summary(name, score, total, wrong, pass_percent=50)

main()
    
questions = {
    "What is the extension of Python files?": "py",
    "Which keyword is used to define a function?": "def",
    "Which data type stores key-value pairs?": "dictionary",
    "Which loop is used to iterate over a sequence?": "for",
    "Which function gives the length of a list?": "len"
}

score = 0

for question, answer in questions.items():
    print("\n", question)

    user_answer = input("Your answer: ").lower().strip()

    if user_answer == answer:
        print("Correct!")
        score += 1
    else:
        print("Wrong! Correct answer:", answer)

print("\nFinal Score:", score, "/", len(questions))
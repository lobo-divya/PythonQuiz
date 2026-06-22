print("===== QUIZ APP =====")

questions = [
    {
        "q": "1. What is Python?",
        "options": ["A. Snake", "B. Programming Language", "C. Movie"],
        "answer": "B"
    },
    {
        "q": "2. What is 2 + 2?",
        "options": ["A. 3", "B. 4", "C. 5"],
        "answer": "B"
    },
    {
        "q": "3. Which keyword is used for loop in Python?",
        "options": ["A. for", "B. if", "C. def"],
        "answer": "A"
    },
    {
        "q": "4. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. <!-- -->"],
        "answer": "B"
    },
    {
        "q": "5. Which data type is used for text?",
        "options": ["A. int", "B. str", "C. float"],
        "answer": "B"
    },
    {
        "q": "6. What does CPU stand for?",
        "options": ["A. Central Processing Unit", "B. Computer Power Unit", "C. Control Program Unit"],
        "answer": "A"
    },
    {
        "q": "7. Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. fun"],
        "answer": "B"
    },
    {
        "q": "8. Which operator is used for exponentiation?",
        "options": ["A. ^", "B. **", "C. %"],
        "answer": "B"
    },
    {
        "q": "9. What is the output of print(3 * 2)?",
        "options": ["A. 6", "B. 5", "C. 32"],
        "answer": "A"
    },
    {
        "q": "10. Which of the following is a loop?",
        "options": ["A. for", "B. class", "C. import"],
        "answer": "A"
    }
]

while True:
    score = 0

    print("\n===== START QUIZ =====")

    for i in questions:
        print("\n" + i["q"])
        for opt in i["options"]:
            print(opt)

        ans = input("Enter answer (A/B/C): ").upper()

        if ans == i["answer"]:
            print("Correct")
            score += 1
        else:
            print("Wrong")

    print("\n===== RESULT =====")
    print("Score:", score, "/ 10")

    percentage = (score / 10) * 100
    print("Percentage:", percentage)

    if percentage == 100:
        print("Excellent")
    elif percentage >= 60:
        print("Good")
    else:
        print("Need improvement")

    retry = input("\nDo you want to play again? (y/n): ").lower()

    if retry != "y":
        print("Thanks for playing")
        break
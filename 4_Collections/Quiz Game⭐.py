
                          # >>>> QUIZ GAME <<<<

questions  = (" Which planet is known as the 'Red Planet'?",
             "Who painted the Mona Lisa?",
             "Which is the longest river in the world?",
             " What is the hardest natural substance on Earth?",
             "In what year did World War II end?",
             "Who was the first person to walk on the moon?")

options = (("a) Venus", "b) Mars", "c) Jupiter", "d) Saturn"),
           ("a) Michelangelo", "b) Raphael", "c) Leonardo da Vinci", "d) Donatello"),
           ("a) Nile", "b) Amazon", "c) Yangtze", "d) Mississippi"),
           ( "a) Gold", "b) Diamond", "c) Iron", "d) Quartz"),
           ("a) 1943", "b) 1939", "c) 1950", "d) 1945"),
           ( "a) Neil Armstrong", "b) Buzz Aldrin", "c) Michael Collins", "d) Yuri Gagarin"))

answers = ("b", "c", "a", "b", "d" , "a")

guesses = []
score = 0
question_num = 0

for question in questions:
    print(question)

    for option in options[question_num]:
        print(option)

    guess = input("Enter ( a, b, c, d):").lower()
    guesses.append(guess)

    if guess == answers[question_num]:
        score = score + 1
        print("##>>  CORRECT!  <<##")
    else:
        print("##>>  INCORRECT!  <<##")
        print(f"{answers[question_num]} is the correct answer")

    question_num = question_num + 1

    print("-"*25)

print("-"*30)
print("        RESULT       ")
print("-"*30)

print("answers:",end="")
for answer in answers:
    print(answer,end=",")
print()

print("guesses:",end="")
for guess in guesses:
    print(guess,end=",")
print()

score = int(score / len(questions) * 100)
print(f"Your score is {score}% 👀")





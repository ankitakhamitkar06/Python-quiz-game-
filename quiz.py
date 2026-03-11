count = 0
questions =[
    {"questions":"Which is the highest mountain peak in india?", "answer":"kanchenjunga"},
    {"questions":"Which is the largest ocean on earth?","answer":"pacific ocean"},
    {"questions":"Which continent is known as dark continent?", "answer":"africa"},
    {"questions":"Where is the headquarter of WHO?", "answer":"switzerland"},
    {"questions":"Which planet is known as the red planet?", "answer":"mars"},
    {"questions":"Which is the longest river in india?", "answer":"ganga"},
    {"questions":"Which country is known as land of rising sun?", "answer":"japan"},
    {"questions":"How many bones are there in human ear?", "answer":"3"},
    {"questions":"What has hands but cannot clap?", "answer":"clock"},
    {"questions":"Which is the largest mammal on the earth?", "answer":"blue whale"},
    {"questions":"Which planet is close to sun?", "answer":"mercury"},
    {"questions":"What comes once in minute, twice in a moment but never in a thousand years?", "answer":"Letter M"},
    {"questions":"What comes once in year, twice in week and not in month?", "answer":"letter e"},
    {"questions":"Which is the smallest country in the world?", "answer":"vatican city"},
    {"questions":"How many bones do adult human have?", "answer":"206"},
    ]
for q in questions:
    print(q["questions"])
    user_answer = input("Enter your answer:").lower()

    if user_answer == q["answer"]:
        print("That's correct!!\n")
        count = count +1

    else :
        print("Sry That's wrong")
        print("Correct answer is:",q["answer"],"\n")

print("Final score:", count)

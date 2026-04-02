import json

with open("questions.json", 'r') as file:
    data = json.load(file)

score = 0

for question in data:
    print("\n" + question["question_text"])
    
    for i, option in enumerate(question["options"]):
        print(f"{i + 1}. {option}")
    
    user_choice = int(input("Enter the option: "))
    question["user_choice"] = user_choice
    
    if user_choice == question["correct_answer"]:
        question["result"] = "Correct"
        score += 1
    else:
        question["result"] = "Wrong"

print("\n--- Results ---\n") 
for index, question in enumerate(data):
    
    print(f"{index + 1}. {question['result']}, "
          f"Your Answer: {question['user_choice']}, "
          f"Correct Answer: {question['correct_answer']}")

print("\nYour Score is:", score, "/", len(data))

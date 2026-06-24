# Ques: Create a program capable of displaying questions to the user like KBC. Use List data type to store the questions and their correct answers. Display the final amount the person is taking home after playing the game.

# Solution:-

Q1 = "Who is the president of India?"
que1_opts=["a. Draupadi Murmu", "b. Narendra Modi", "c. APJ Abdul Kalam", "d. Amit Shah"]

Q2 = "Who is the national bird of India?"
que2_opts=["a. Hen", "b. Peacock", "c. Duck", "d. Penguin"]

Q3 = "Who is the national animal of India?"
que3_opts=["a. Lion", "b. Bear", "c. Tiger", "d. Cheetah"]

Q4 = "Which colour is there in the Indian Flag?"
que4_opts=["a. Blue", "b. Red", "c. Four Colours", "d. Tricolour"]

Q5 = "When is Gandhi Jayanti celebrated?"
que5_opts=["a. 1 oct", "b. 2 oct", "c. 3 oct", "d. 4 oct"]

ques_list=[Q1,Q2,Q3,Q4,Q5]

amount_won = 0
count = 0
right_ans = 0
for i in ques_list:
    count+=1
    print(f"\nQues{count}. {i}")
    if i == Q1:
        print("Options are: ")
        for j in range(4):
            print(que1_opts[j])
        user_ans = input("Enter your chosen option (alphabet only): ")
        if user_ans.lower() == "a":
            print("\nRight Answer! Let's move to the next question!")
            right_ans = 1
            amount_won+=2000
        else:
            print("\nOOPS! WRONG ANSWER!!")
            break
    if i == Q2:
        print("Options are: ")
        for j in range(4):
            print(que2_opts[j])
        user_ans = input("Enter your chosen option (alphabet only): ")
        if user_ans.lower() == "b":
            print("\nRight Answer! Let's move to the next question!")
            right_ans = 2
            amount_won+=4000
        else:
            print("\nOOPS! WRONG ANSWER!!")
            break
    if i == Q3:
        print("Options are: ")
        for j in range(4):
            print(que3_opts[j])
        user_ans = input("Enter your chosen option (alphabet only): ")
        if user_ans.lower() == "c":
            print("\nRight Answer! Let's move to the next question!")
            right_ans = 3
            amount_won+=8000
        else:
            print("\nOOPS! WRONG ANSWER!!")
            break
    if i == Q4:
        print("Options are: ")
        for j in range(4):
            print(que4_opts[j])
        user_ans = input("Enter your chosen option (alphabet only): ")
        if user_ans.lower() == "d":
            print("\nRight Answer! Let's move to the last question!")
            right_ans = 4
            amount_won+=16000
        else:
            print("\nOOPS! WRONG ANSWER!!")
            break
    if i == Q5:
        print("Options are: ")
        for j in range(4):
            print(que5_opts[j])
        user_ans = input("Enter your chosen option (alphabet only): ")
        if user_ans.lower() == "b":
            print("\nRight Answer! You answered all the questions correctly and won the MEGA PRIZE!")
            right_ans = 5
            amount_won+=100000
        else:
            print("\nOOPS! WRONG ANSWER!!")
            break
if right_ans == 0:
    print("\nSorry but you got no answer correct. Better Luck Next Time!")
else:
    print(f"\nCONGRATULATIONS!\nYou answered {right_ans}/5 questions coreectly and won INR {amount_won}/-\nYAYY!")
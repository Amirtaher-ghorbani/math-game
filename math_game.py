import random

def generate_question():
    operations = ['+', '-', '*', '/']
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    operation = random.choice(operations)

    if operation == '/':
        # برای جلوگیری از تقسیم بر صفر
        num1 *= num2

    question = f"{num1} {operation} {num2}"
    answer = eval(question)

    return question, answer

def math_game():
    print("به بازی ریاضی خوش آمدید!")
    score = 0
    for _ in range(5):  # 5 سوال از کاربر می‌پرسیم
        question, answer = generate_question()
        user_answer = float(input(f"سوال: {question} = ? "))
        if user_answer == answer:
            print("جواب درست است!")
            score += 1
        else:
            print(f"جواب نادرست است! جواب صحیح: {answer}")

    print(f"امتیاز شما: {score}/5")

if __name__ == "__main__":
    math_game()
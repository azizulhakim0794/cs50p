# python3 project.py

import random
import cowsay
import signal

def timeout_handler(signum, frame):
    raise TimeoutError

def main():
    score = 0
    wrong_ans = 0
    high_score = 0


    text = input(
    'Are you ready for this 30 seconds game?\n'
    'Press any key to continue, or press "0" to quit: '
)
    print("\n")
    if text == '0':
        return

    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(20)

    try:
        while True:
            user_ans, question = calculate()

            if user_ans == question:
                score += 1
            else:
                wrong_ans += 1

    except TimeoutError:
        print("\n\nTime is up!")


    with open("score.csv") as file:
       high_score = int(file.read())

    if score > high_score:
        with open("score.csv", "w") as file:
            file.write(str(score))
        cowsay.cow(f"Congrats 🏆 new high score: {score}")
    else:
        print("Score:", score)
          
    print("Wrong answers:", wrong_ans)
        
    



def random_x_y():
    x = (random.randint(1, 100))
    y = (random.randint(1, 20))
    return x ,y


def oparator_select():
    oparators = ['+', '-', '*', '//', '%']
    return random.choice(oparators) 


def calculate():
    x, y = random_x_y()
    oparator = oparator_select()
    users_ans = 0
    while True:
        try:
            users_ans = int(input(f"What is {x} {oparator} {y}: "))

            if oparator == "+":
                return users_ans, (x + y)
            elif oparator == "-":
                return users_ans, (x - y)
            elif oparator == "*":
                return users_ans, (x * y)
            elif oparator == "//":
                return users_ans, (x // y)
            else:
                return users_ans, (x % y)
        except ValueError:
            continue


if __name__ == "__main__":
    main()
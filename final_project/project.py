# python3 project.py


import random
import cowsay
import signal


def timeout_handler(signum, frame):
    """Raise an exception when the game timer expires."""
    raise TimeoutError


def random_x_y():
    """Generate two random numbers."""
    x = random.randint(1, 50)
    y = random.randint(1, 20)
    return x, y


def operator_select():
    """Select a random mathematical operator."""
    operators = ["+", "-", "*", "//", "%"]
    return random.choice(operators)


def calculate():
    """Generate a math question and return the user's answer and correct answer."""
    x, y = random_x_y()
    operator = operator_select()

    while True:
        try:
            user_answer = int(input(f"What is {x} {operator} {y}? "))

            if operator == "+":
                correct_answer = x + y
            elif operator == "-":
                correct_answer = x - y
            elif operator == "*":
                correct_answer = x * y
            elif operator == "//":
                correct_answer = x // y
            else:
                correct_answer = x % y

            return user_answer, correct_answer

        except ValueError:
            print("Please enter a valid number!")


def get_high_score():
    """Read the saved high score."""
    try:
        with open("score.csv") as file:
            return int(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(score):
    """Save the new high score."""
    with open("score.csv", "w") as file:
        file.write(str(score))


def main():
    score = 0
    wrong_answers = 0

    print("Welcome to the Math Game!")

    ready = input(
        "\nAre you ready for this 30-second game?\n"
        'Press any key to continue, or press "0" to quit: '
    )

    if ready == "0":
        print("Thanks for playing!")
        return

    print("\nThe game starts now!\n")

    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(30)

    try:
        while True:
            user_answer, correct_answer = calculate()

            if user_answer == correct_answer:
                score += 1
                print("Correct!\n")
            else:
                wrong_answers += 1
                print(f"Wrong! The correct answer was {correct_answer}.\n")

    except TimeoutError:
        print("\nTime is up!")

    except KeyboardInterrupt:
        print("\nGame interrupted!")

    finally:
        signal.alarm(0)

    high_score = get_high_score()

    print("\n========== GAME RESULTS ==========")
    print(f"Correct answers: {score}")
    print(f"Wrong answers:   {wrong_answers}")

    if score > high_score:
        save_high_score(score)
        cowsay.cow(f"Congrats! New high score: {score}")
    else:
        print(f"High score:      {high_score}")

    print("==================================")


if __name__ == "__main__":
    main()

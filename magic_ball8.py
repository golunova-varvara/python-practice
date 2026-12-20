import random

ANSWERS = [
    "It is certain",
    "It is decidedly so",
    "Without a doubt",
    "Yes definitely",
    "You may rely on it",
    "As I see it, yes",
    "Most likely",
    "Outlook good",
    "Yes",
    "Signs point to yes",
    "Reply hazy, try again",
    "Ask again later",
    "Better not tell you now",
    "Cannot predict now",
    "Concentrate and ask again",
    "Don't count on it",
    "My reply is no",
    "My sources say no",
    "Outlook not so good",
    "Very doubtful",
]


def play_round():
    while True:
        question = input("Enter your question: ").strip()
        if question:
            print(random.choice(ANSWERS))
            break
        print("Please enter a question so the magic ball can answer.")


def main():
    while True:
        name = input("Enter your name: ").strip()
        if name:
            break
        print("Name cannot be empty.")

    print(
        f"Hello, {name}! I am a magic ball, "
        "and I know the answer to any of your questions!"
    )

    while True:
        play_round()
        game_continue = input("Ask another question? (yes / no): ")

        if game_continue.strip().lower() != "yes":
            print("Come back if you have any questions!")
            break


if __name__ == "__main__":
    main()
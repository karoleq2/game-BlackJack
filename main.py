from art import logo
import random
should_continue = True
while should_continue:
    choice = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
    if choice == "y":
        print("\n" * 30)
        print(logo)
        cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
        user_cards = []
        computer_cards = []
        user_score = 0
        computer_score = 0
        while len(user_cards) < 2:
            if user_score > 21 and 11 in user_cards:
                user_cards.remove(11)
                user_cards.append(1)
                user_score -= 10
            else:
                user_cards.append(random.choice(cards))
                user_score += user_cards[-1]
        while computer_score < 17 and computer_score <= 21:
            computer_cards.append(random.choice(cards))
            computer_score += computer_cards[-1]
        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")
        should_add_cart = True
        while should_add_cart:
            chose = input("Type 'y' to get another card, 'n' to pass: ")
            if chose == "y":
                user_cards.append(random.choice(cards))
                user_score += user_cards[-1]
                if user_score <= 21:
                    print(f"Your cards: {user_cards}, current score: {user_score}")
                    print(f"Computer's first card: {computer_cards[0]}")
                else:
                    should_add_cart = False
            if chose == "n":
                should_add_cart = False
        print(f"Your final hand: {user_cards}, final score: {user_score}")
        print(f"Computer's final hand: {computer_cards}, final score: {computer_score} ")
        if user_score > computer_score and user_score <= 21:
            print("Opponent went over. You win :)")
        elif user_score < computer_score and computer_score > 21:
            print("Opponent wen over. You win :)")
        elif user_score == computer_score and user_score <= 21 and computer_score <= 21:
            print("You draw!")
        else:
            print("You lose :(")
    if choice == "n":
        should_continue = False
        print("\n" * 30)
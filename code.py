#Day 10
#First Capstone project
from hangman_art import blackjack
import random

print(blackjack)

cards=[11, 2, 3, 4, 5, 6, 7, 8, 9,10, 10, 10, 10]
c1 = random.choice(cards)
c2 = random.choice(cards)
c3 = random.choice(cards)
c4 = random.choice(cards)
c5 = random.choice(cards)
c6 = random.choice(cards)
#Part 1
def current_score1(c1, c2):
    return c1 + c2
score1 = current_score1(c1, c2)


def current_score2(c1, c2, c4):
    return c1 + c2 + c3
score2 = current_score2(c1, c2, c4)


def dealers_score(c3, c5):
    return c3 + c5
dscore = dealers_score(c3, c5)

def dealers_score2(c3,c5,c6):
    return c3+c5+c6
dscore2 = dealers_score2(c3, c5, c6)

def BLACK_JACK():

    q1=input("Do you want to play a game of blackjack? 'y' or 'n':\n").lower()
    if q1=="y":
        print(f"Your cards:[{c1}, {c2}], Current score = {current_score1(c1,c2)}\nDealer's first card: {c3}, Dealer's Score = {c3}")
    else:
        print("Okay, Maybe next time!")
        print("\n"*20)




    #Part 2
    q2=input("Do you want to pick another card? 'y' or 'n': ")
    if q2=="y":
        if dscore<=16:
            print(f"Your cards:[{c1}, {c2}, {c4}], Current score = {current_score2(c1, c2, c4)}\nDealer's final card: {c5},Dealer's score = {dealers_score2(c3, c5, c6)}")
        elif dscore>=17:
            print(f"Your cards:[{c1}, {c2}, {c4}], Current score = {current_score2(c1,c2, c4)}\nDealer's final card: {c5},Dealer's score = {dealers_score(c3, c5)}")
    else:
        #staying_alive=False
        if dscore<=16:
            print(f"Your cards:[{c1}, {c2}], Current score = {current_score2(c1, c2, c4)}\nDealer's final card: {c5},Dealer's score = {dealers_score2(c3, c5, c6)}")
        elif dscore>=17:
            print(f"Your cards:[{c1}, {c2}, {c4}], Current score = {current_score2(c1,c2, c4)}\nDealer's final card: {c5},Dealer's score = {dealers_score(c3, c5)}")



    #Part 3
    staying_alive=True
    while staying_alive:
        if score2>21:
            staying_alive=False
            print("Dealer wins")
        elif score2<21 and score2>dscore:
            print("you win")
        elif score2<21 and score2>dscore2:
            print("You win")
        elif score1==21:
            staying_alive=False
            print("Black Jack!\nyou win")
        elif score2==dscore:
            staying_alive=False
            print("Push, Its a draw!")


still_game=True
while still_game:
    if score1>21:
        still_game=False
    else:
        BLACK_JACK()

#import random
#
#def deal_card():
#    """Returns a random card from the deck"""
#    cards=[11, 2, 3, 4, 5, 6, 7, 8, 9,10, 10, 10, 10]
#    card=random.choice(cards)
#    return card
#
#
#def calculate_score(cards):
#    """Take a list of cards and return score calculated by that list"""
#    if 11 in cards and 10 in len(cards) ==2:
#        return 0
#
#    #Dont have this
#    if 11 in cards and sum(cards)>21:
#        cards.remove(11)
#        cards.append(1)
#
#    return sum(cards)
#
#"""To see who has won, lost or a draw"""
#def compare(u_score, c_score):
#    if user_score==c_score:
#        return "Draw"
#    elif c_score>user_score==0:
#        return"Lose, opponent has Blackjack"
#    elif user_score==0:
#        return"Win, with a Blackjack"
#    elif user_score>21:
#        return "You went over. You lose"
#    elif c_score>21:
#        return "Opponent went over, You win"
#    elif user_score>c_score:
#        return"You win"
#    else:
#        return"You lose"
#
#
#def play_game():
#    print(blackjack)
#
#
#user_cards=[]
#computer_cards=[]
#computer_score=-1
#user_score=-1
#is_game_over=False
#
#for _ in range(2):
#    user_cards.append(deal_card())
#    computer_cards.append(deal_card())
#
#
#while not is_game_over:
#    user_score=calculate_score(user_cards)
#    computer_score=calculate_score(computer_cards)
#    print(f"Your cards: {user_cards}, current score: {user_score}")
#    print(f"Computer's first cards: {computer_cards[0]}")
#
#    if user_score==0 or computer_score==0 or user_score>21:
#        is_game_over=True
#    else:
#        user_should_deal=input("type 'y' to hit and 'n' to stand: ")
#        if user_should_deal=="y":
#            user_cards.append(deal_card())
#        else:
#            is_game_over=True
#
#    while computer_score!=0 and computer_score<17:
#        computer_cards.append(deal_card())
#        computer_score=calculate_score(computer_cards)
#        print(f"Your final hand: {user_cards}, final score: {user_score}")
#        print(f"Computer's final cards: {computer_cards}, final score: {computer_score}")
#        print(compare(user_score, computer_score))
#
#while input("Do you want to play a game of Blackjack? 'y' or 'n'").lower()=="y":
#    print("\n"*20)
#    play_game()

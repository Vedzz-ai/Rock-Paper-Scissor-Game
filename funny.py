import random
choices = ["rock","paper","scissors"]
scores = {"you" : 0 , "cpu" : 0, "draws" : 0}
def get_winner(you,cpu):
    beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    if you == cpu:
        return "draws"
    elif beats[you] == cpu:
        return "you"
    else:
        return "cpu"
    
def play_game():
    print("Rock Paper Scissors- First to 5 wins!\n")
    while scores["you"] < 5 and scores["cpu"] < 5:
        print(f"Score - You : {scores['you']} | Cpu: {scores['cpu']} | Draws: {scores['draws']}")
        user = input("\nEnter rock / paper / scissors (or 'quit') : ").lower()
        if user == "quit":
            break
        if user not in choices:
            print("Invalid choice ! Try again.\n")
            continue
        cpu = random.choice(choices)
        print(f"\nYou chose :       {user}")
        print(f"Computer chose:  {cpu}")
        result = get_winner(user,cpu)

        if result == "draws":
            print("Its draw !")
            scores["draws"] += 1
        elif result == "you":
            print("You win this round!")
            scores["you"] += 1
        else:
            print("Computer wins this round !")
            scores["cpu"] += 1
    print("\n-- FINAL SCORE --")
    print(f"You: {scores['you']}  | Cpu: {scores['cpu']} | Draws: {scores['draws']} ")
    if scores["you"] >= 5 :
        print("You won the match Congrats !")
    elif scores["cpu"] >= 5:
        print("Computer won the match ! Better luck next time.")
    else :
        print("Thanks for playing")     
play_game()            
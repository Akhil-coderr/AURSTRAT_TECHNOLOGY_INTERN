import random
class RPS:
    def get_choices(self):
        user_choice=input("Enter your choice [ROCK,PAPER,SCISSOR]->'[R/P/S]':").upper()
        while user_choice not in ['R','S','P']:
            print("Enter valid choice!")
            user_choice=input("Enter your choice [ROCK,PAPER,SCISSOR]->'[R/P/S]':").upper()
        options=["R","P","S"]
        computer_choice=random.choice(options)
        self.choices={"Player":user_choice,"Computer":computer_choice}
        print(self.choices) 

    def get_results(self,Player,Computer):
        if self.choices["Player"]=="R":
            py="ROCK"
        elif self.choices["Player"]=="P":
            py="PAPER"
        else:
            py="SCISSOR"
        if self.choices["Computer"]=="R":
            cmp="ROCK"
        elif self.choices["Computer"]=="P":
            cmp="PAPER"
        else:
            cmp="SCISSOR"
        print(f"you chose {py}, computer chose {cmp}, So...")
        if Player == Computer:
            return "IT'S A TIE!!"
        elif Player=="R"and Computer=="S":
            return "THE USER WINS!!"
        elif Player =="R" and Computer == "P":
            return "THE COMPUTER WINS!!"
        elif Player == "P" and Computer =="R":
            return "THE USER WINS!!"
        elif Player =="S" and Computer =="R":
            return "THE COMPUTER WINS!!"
        elif Player =="P" and Computer =="S":
            return "THE COMPUTER WINS!!"
        elif Player =="S" and Computer =="P":
            return "THE USER WINS!!"
        else:
            return "INVALID OUTCOME!!"
    def play(self):
        n=True
        while n:
            self.get_choices()
            scores=self.get_results(self.choices["Player"],self.choices["Computer"])
            print(scores)
            while n:
                n=bool(int(input("do you wanna play again(y-1,n-0)")))
                if not n:
                    break
                self.get_choices()
                scores=self.get_results(self.choices["Player"],self.choices["Computer"])
                print(scores)

            print("Thanks for playing !")
            break

rps=RPS()
rps.play()
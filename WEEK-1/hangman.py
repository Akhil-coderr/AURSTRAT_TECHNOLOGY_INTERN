import random as rd

class hangman():
    def __init__(self):
        secret_list = [
    "apple",
    "banana",
    "mango",
    "grape",
    "orange",
    "pear",
    "peach",
    "melon",
    "cherry",
    "guava",
    "kiwi",
    "lemon",
    "pineapple",
    "watermelon",
    "strawberry",
    "blueberry",
    "papaya",
    "pomegranate",
    "coconut",
    "apricot"]

        self.hints="THE WORD IS A FRUIT."
        self.secret=rd.choice(secret_list)
        clue={key: self.hints for key in secret_list}
        self.user_chances=len(self.secret)+2
        print()
        print(clue[self.secret])

        for i in range(len(self.secret)):
            print('_ ',end=" ")
        print()

    def play(self):
        self.correct=[]
        while self.user_chances>0:
            while True:
                g=input("\nEnter a letter to guess :").upper()
                if g.isalpha() and len(g)==1:
                    break
                else:
                    print("Enter a Valid Single letter!")

            if g in self.correct:
                print("You had already guessed the letter! 😃")

            if g in self.secret.upper():
                for k in self.secret.upper():
                    if g == k:
                        self.correct.append(g)
            else:
                print("Your guess is Wrong.")
                self.user_chances-=1

            for f in self.secret.upper():
                if f in self.correct:
                    print(f,end=" ")
                else:
                    print('_ ',end=" ")

            print(f"\nChances left : {self.user_chances}")

            if self.user_chances ==0:
                print("\nGame Over!  😭 You didn't guess the word.")
                print(f"The correct word is '{self.secret}'")

            count=0
            for k in self.secret.upper():
                if k in self.correct:
                    count+=1

            if count == len(self.secret):
                print("you had guessed the word Correctly! 😃")
                break

def play_again():
    hg=hangman()
    hg.play()
    while True:
        ch=input("\ndo you wanna play again '[y/n]' :").lower()
        if ch not in ['y','n']:
            print("Enter a valid input of y/n")
        if ch in ['y','n']:
            if ch =='y':
                hg.__init__()
                hg.play()
            else:
                print("Thanks for playing! 🙏")
                break

if __name__ =="__main__":
    play_again()
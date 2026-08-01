import random as rd
import pygame 


class slotmachine:

    MAX_LINES=3
    MAX_BET=100
    ROWS=3
    COLS=3
    symbols=['🍒','🍋','🔔','💎','7️⃣']
    symbol_value=[2,2,5,10,10]
    value=dict(zip(symbols,symbol_value))
    symbol_count=[3,3,2,1,1]
    reel=dict(zip(symbols,symbol_count))

    def __init__(self):
        print("\nWelcome to Slot Machine! 🎰\n")
        self.balance = self.deposit()
        while self.balance>=0:
            print(f"\nYour current balance is ${self.balance}")
            number_of_lines= self.lines_to_bet()
            while True:
                bet_amount = self.get_bet()
                self.total_bet = bet_amount * number_of_lines
                while self.total_bet > self.balance:
                    print(f"You do not have enough balance to bet,your current balance is ${self.balance}.")
                    bet_amount =self.get_bet()
                    self.total_bet = bet_amount * number_of_lines
                break
            print()
            print(f"You are betting ${bet_amount} on {number_of_lines} lines, Your total possible bid is ${self.total_bet}")
            print()
            slots=self.spin(self.ROWS,self.COLS)
            self.reels=self.print_slots(slots)
            self.wins=self.win(slots,number_of_lines,self.value,bet_amount)
            self.balance+=self.wins    
            if self.balance<=0:
                a=input(f"your current balance is ${self.balance},do you want to deposit? [press enter to deposit/n to continue]").lower()
                if a!='n':
                    self.balance = self.deposit()
            print(f"Your current balance is ${self.balance}")
            n=input("Do you wanna play again [press enter to play/q to quit] :").lower()
            if n=='q':
                print(f"You'r leftover with ${self.balance}")
                print("Thanks for playing.")
                break

    def win(self,res,lines,values,bet):
        wins=0
        self.wins_lines=[]
        for i in range(lines):
            if res[0][i] == res[1][i] == res[2][i]:
                print(f"\nWOO... you had won on the line {i+1}")
                self.wins_lines.append(i+1)
                wins+=values[res[0][i]]*bet
            else:
                print(f"\nSorry, you had lost on the line {i+1}.")
        if wins>0:
            print(f"\nYou had won on the lines")
            for i in self.wins_lines:
                print(i)
            print(f"\nYou had won ${wins}!!")
        else:
            print(f"\nBetter luck next time")
        return wins-self.total_bet
    
    def print_slots(self,reel):
        for j in range(len(reel)):
            for i,k in enumerate(reel):
                if i<2:
                    print(k[j],end=' | ')
                else:
                    print(k[j],end='')
            print()

    def spin(self,ROWS,COLS):
        pygame.init()
        pygame.mixer.init()                                                                                # Initialize the mixer module
        sound_effect = pygame.mixer.Sound(r"D:\D-DOWNLOADS\money-counting-machine-sfx-406495.mp3")         # Load the sound effect
        print("SPINNING... \n")
        sound_effect.play()                                                 # Play the sound effect
        pygame.time.delay(1450)                                             # Delay for 2 seconds
        col=[]
        for k,v in self.reel.items():
            for i in range(v):
                col.append(k)
        winnings=[]
        for r in range(ROWS):
            wins=[]
            current_symbols=col[:]
            for c in range(COLS):
                val=rd.choice(current_symbols)
                current_symbols.remove(val)
                wins.append(val)
            winnings.append(wins)
            print()
        pygame.quit()
        return winnings

    def deposit(self):
        while True:
            try:
                amount=int(input("Enter your deposit Amount : $"))
            except ValueError:
                print("Try entering a valid Amount.")
                continue
            if amount<=0:
                print("Enter a postive Amount.")
                continue
            break
        return amount

    def lines_to_bet(self):
        while True:
            try:
                lines=int(input(f"Enter the number of lines to bet on [1 - {self.MAX_LINES}]: "))
            except ValueError:
                print("Try entering a valid number of lines.")
                continue
            if lines<=0 or lines>self.MAX_LINES:
                print("Enter a valid line.")
                continue
            break
        return lines          

    def get_bet(self):
        while True:
            try:
                bet=int(input(f"Enter the bet amount [$1 - ${self.MAX_BET}]: "))
            except ValueError:
                print("Try entering a valid Bet Amount.")
                continue
            if bet<=0 or bet>self.MAX_BET:
                print("Enter a valid Bet.")
                continue
            break
        return bet  
    
my_machine=slotmachine()
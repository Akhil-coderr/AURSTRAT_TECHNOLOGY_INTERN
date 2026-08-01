import random
comp=[1,2,3,4,5,6]
n=0
class handcricket:
    def batfirst(self):
        i=1;run=0
        while i>n:
                global target1
                a=int(input("enter any number(1-6) :"))
                if a>0 and a<=6:
                    c_choice=random.choice(comp)
                    print(f"computer put {c_choice}")
                    if a==c_choice:
                        print("You are OUT!!")
                        if run ==0:
                            print(f"Total runs scored 0,you need to defend 0 to draw the match!")
                            target1=run
                            break
                        print(f"Total runs scored {run},you need to defend {run} to win the match!")
                        target1=run
                        break
                    run =run +a
                    print(f"current runs {run}")
                    i+=1
                else:
                    print("enter any valid number from 1 to 6, Try again.")

    def chasebat(self):
        i=1;run=0
        while i>n:
                if target2== run:
                    a=int(input("enter any number(1-6) :"))
                    if a>0 and a<=6:
                        c_choice=random.choice(comp)
                        print(f"computer put {c_choice}")
                        if a==c_choice:
                            print("You are OUT!!")
                            print(f"Total runs scored {run}\nMATCH DRAW. SUPEROVER!")
                            break 
                        run =run +a
                        print(f"current runs {run}")
                        i+=1 
                    else:
                        print("enter any valid number from 1 to 6, Try again.") 
                elif target2>run:
                    a=int(input("enter any number(1-6) :"))
                    if a>0 and a<=6:
                        c_choice=random.choice(comp)
                        print(f"computer put {c_choice}")
                        if a==c_choice:
                            print("You are OUT!!")
                            print(f"Computer wins...\nTotal runs scored {run}\nWE LOST THE MATCH.")
                            break
                        run =run +a
                        print(f"current runs {run}")
                        i+=1
                    else:
                        print("enter any valid number from 1 to 6, Try again.")    
                else:
                    print(f"Total runs scored {run}\nYhaHoo  TARGET CHASED! \nWE WON THE MATCH!" )
                    break

    def bowlfirst(self):
        i=1;run=0
        while i>n:
                a=int(input("enter any number(1-6) :"))
                global target2
                if a>0 and a<=6:
                    c_choice=random.choice(comp)
                    print(f"computer put {c_choice}")
                    if a==c_choice:
                        print("WICKET!!")
                        print(f"Total runs scored {run},you need to chase {run+1} to win the match!")
                        target2=run
                        break
                    run =run +c_choice
                    print(f"current runs {run}")
                    i+=1
                else:
                    print("enter any valid number from 1 to 6, Try again.")


    def defendbowl(self):
        i=1;run=0
        while i>n:  
                if target1==run:
                    a=int(input("enter any number(1-6) :"))
                    if a>0 and a<=6:
                        c_choice=random.choice(comp)
                        print(f"computer put {c_choice}")
                        if a==c_choice:
                            print("WICKET!!")   
                            print(f"Total runs scored {run}\nMATCH DRAW. SUPEROVER!")
                            break 
                        run =run +c_choice
                        print(f"current runs {run}")
                        i+=1 
                    else:
                        print("enter any valid number from 1 to 6, Try again.")  
                elif target1>run:
                    a=int(input("enter any number(1-6) :"))
                    if a>0 and a<=6:
                        c_choice=random.choice(comp)
                        print(f"computer put {c_choice}")
                        if a==c_choice:
                            print("WICKET!!")
                            print(f"Total runs scored {run}\nYhaHoo  TARGET Defended! \nWE WON THE MATCH BY {target1-run} runs!")
                            break
                        run =run +c_choice
                        print(f"current runs {run}")
                        i+=1
                    else:
                        print("enter any valid number from 1 to 6, Try again.") 
                else:
                    print(f"Computer wins...\nTotal runs scored {run}\nWE LOST THE MATCH.")  
                    break
    def start_playing(self):
        b=int(input("Do you want to bat first or bowl first!(bat-1,bowl-0) :"))
        if b==1:
            print("let's put the target on board!\n")
            self.batfirst()
            print("Come on let's defend the score!")
            self.defendbowl()    
        elif b==0:
            print("let's chase the score on board!\n")
            self.bowlfirst()
            print("let we chase it off!")
            self.chasebat()
        else:
            print("invalid choice...")
    def play_again(self):
        while True:
            print(" * "*15)
            self.pl_ag=input("Do you want to play again[y/n]:").lower()
            while self.pl_ag not in ['y','n']:
                print("enter a valid prompt!")
                self.pl_ag=input("\nDo you want to play again[y/n]:")
            if self.pl_ag =='y':
                self.start_playing()
            else: 
                print("\nThanks for playing!\n")
                break
       

h1=handcricket()
h1.start_playing()
h1.play_again()
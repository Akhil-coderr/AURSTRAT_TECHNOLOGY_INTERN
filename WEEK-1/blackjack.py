import random as rd

class cards:
    def __init__(self,suit,rank):
        self.suit=suit
        self.rank=rank
    def __repr__(self):
        return self.rank["rank"]+" of "+self.suit

class decks:
    def __init__(self):
        suit=["Heart","Spade","Diamond","Club"]
        rank=[{"rank":'A',"value":11},
            {"rank":'2',"value":2},
            {"rank":'3',"value":3},
            {"rank":'4',"value":4},
            {"rank":'5',"value":5},
            {"rank":'6',"value":6},
            {"rank":'7',"value":7},
            {"rank":'8',"value":8},
            {"rank":'9',"value":9},
            {"rank":'10',"value":10},
            {"rank":'K',"value":10},
            {"rank":'Q',"value":10},
            {"rank":'J',"value":10}]
        self.deck=[cards(s,r) for s in suit for r in rank]

    def shuffle(self):
        if len(self.deck)>1:
            rd.shuffle(self.deck)

    def deal(self,number):
        if len(self.deck)>0:
            self.card=[self.deck.pop() for i in range(0,number)]
            return self.card
        else:
            return "All cards are removed from the deck!"
    
class hands:
    def __init__(self,dealer=False):
        self.dealer=dealer
        self.card=[]
        self.value=0
    def add_card(self,cards_list):
        self.card.extend(cards_list)
    def cal_val(self):
        self.value=0
        for cd in self.card:
            if  cd.rank["value"] ==11 and cd.rank["value"]==11 <0:
                if self.value<=10:
                    card_value=cd.rank["value"] 
                    self.value+=card_value
                else:
                    card_value=cd.rank["value"]-10 
                    self.value+=card_value
                continue
            card_value=cd.rank["value"]    
            self.value+=card_value
    def ret_val(self):
        self.cal_val()
        return self.value
    def blackjack(self):
            return self.ret_val()==21

    def display(self,show_all_dealer_cards=False):
        print(f'{"Dealer's " if self.dealer else "Your's"} hand :\n')
        for index,cds in enumerate(self.card):
            if index==0 and self.dealer and not show_all_dealer_cards and not self.value:
                print("hidden!")
                continue
            print(cds)
        if not self.dealer:
           print(f"Value :{self.ret_val()}")
        print()
        

class game:
    def __init__(self):
        self.p=0
        self.d=0
    def play(self):

        game_no=0
        games_to_play=0
        while games_to_play<=0:
            try:
                games_to_play=int(input("How many games do you wanna play! "))
            except ValueError:
                print("Enter a valid number!")
        while game_no < games_to_play:
            game_no+=1

            d1=decks()
            d1.shuffle()

            playerhand=hands()
            dealerhand=hands(True)

            for i in range(2):
                playerhand.add_card(d1.deal(1))
                dealerhand.add_card(d1.deal(1))

            print('*'*30)
            print(f"game {game_no} of {games_to_play}")
            print('*'*30)

            playerhand.display()
            dealerhand.display()


            if self.win(playerhand,dealerhand):
                continue
                

            choice=" "
            while playerhand.ret_val()<21 and choice not in ["s","stand"]:
                choice=input("enter a choice 'hit' or 'stand' or '[h/s]' :").lower()
                print()
                while choice not in ['s','stand','h','hit']:
                    choice=input("enter a valid choice 'hit' or 'stand' or '[h/s]':").lower()
                    print()
                if choice in ['h','hit']:
                    playerhand.add_card(d1.deal(1))
                    playerhand.display()

            if self.win(playerhand,dealerhand):
                continue
                

            playerhand_vl=playerhand.ret_val()
            dealerhand_vl=dealerhand.ret_val()

            while dealerhand_vl<17:
                dealerhand.add_card(d1.deal(1))
                dealerhand_vl=dealerhand.ret_val()           

            dealerhand.display(show_all_dealer_cards=True)
    
            if self.win(playerhand,dealerhand):
                continue

            print("\nfinal results")
            print("your hand ",playerhand_vl)
            print("dealer hand",dealerhand_vl,"\n")

            self.win(playerhand,dealerhand,True)
        if self.p>self.d:
            print(f"Out of {games_to_play} games you won {self.p} games, Most of the games Played so far has been won by you! 😃")
        elif self.p==self.d:
            print(f"Out of {games_to_play} games both have won equal number of games i.e {self.p} games,Played so far. 😑")
        else:
            print(f"Out of {games_to_play} games Dealer has won {self.d} games, Most of the games played so far has been won by Dealer. 😭")
        print("\nThanks for playing! 🙏")



    def win(self,playerhand,dealerhand,game_over=False):
        if not game_over:
            if playerhand.ret_val()>21:
                print("You are busted. Dealer wins! 😭 ")
                self.d+=1
                return True
            elif dealerhand.ret_val()>21:
                print("Dealer got busted! You win!  😃")
                self.p+=1
                return True
            elif playerhand.blackjack() and dealerhand.blackjack():
                print("Both hit BlackJack! It's a Tie. 😑")
                self.p+=0.5
                self.d+=0.5
                return True
            elif playerhand.blackjack():
                print("you have Blackjack, you won!  😃")
                self.p+=1
                return True
            elif dealerhand.blackjack():
                print("Dealer have Blackjack,Dealer wins! 😭")
                self.d+=1
                return True
        else:
            if playerhand.ret_val() > dealerhand.ret_val():
                self.p+=1
                print("you won!  😃")
                return True
            elif playerhand.ret_val() == dealerhand.ret_val():
                self.p+=0.5
                self.d+=0.5
                print("It's a Tie. 😑")
                return True
            else:
                self.d+=1
                print("Dealer wins! 😭")
                return True
        return False

g1=game()
g1.play()
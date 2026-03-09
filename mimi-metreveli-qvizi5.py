class Ticket:
    def __init__(self, film_name, ticket_price, ticket_quantity, language="Geo"):
        self.film_name = film_name
        self.ticket_price = ticket_price
        self.ticket_quantity = ticket_quantity
        self.language = language

    def __str__(self):
        print(
            f"name: {self.film_name} price: {self.ticket_price} quantity: {self.ticket_quantity} language: {self.language}")
    def __le__(self, other, quantity):
        if self.ticket_quantity<=other.ticket_quantity:
            print("true")
        else:
            print("false")
        if other.ticket_quantity<=quantity:
            print(f"{other.ticket_quantity} is less or equal then {quantity}")
        else:
            print(f"{other.ticket_quantity} is more than {quantity}")
class User:
    def __init__(self,user_name,balance):
        self.user_name=user_name
        self.balance=balance
    def __str__(self):
        print(f"name: {self.user_name} balance: {self.balance}")
    def deposit(self,deposit_amount):
        self.balance+=deposit_amount
    def buying_a_ticket(self,ticket,quantity):
        if ticket.ticket_price*quantity<=self.balance and ticket.ticket_quantity>=quantity:
            self.balance-=ticket.ticket_price*quantity
            ticket.ticket_quantity-=quantity
            print(f"you bought {quantity} tickets")
        elif ticket.ticket_price*quantity>self.balance:
            print("not enough balance")
        else:
            print("not enough tickets left")
user1=User("mimi",200)
user1.deposit(200)
user1.__str__()
ticket1=Ticket("Zootopia 2",20,4,"Eng")
ticket1.__str__()
ticket2=Ticket("John Wick",20,3,"Eng")
ticket2.__str__()
ticket1.__le__(ticket2,5)
user1.buying_a_ticket(ticket1,2)
user1.buying_a_ticket(ticket2,4)
user2=User("gia",60)
user2.buying_a_ticket(ticket1,3)
user2=User("gia",0)
user2.buying_a_ticket(ticket1,3)
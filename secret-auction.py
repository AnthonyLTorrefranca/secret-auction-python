
bidding_logo = """
                  ___________
                 |           |
                 |  BIDDING  |
                 |___________|
                       | |
                       | |
                       | |
                       |_|

      _   _
     ( '  .  ' )
    ____________
   |____________|
"""
print(bidding_logo)
bidders = {}

start = True
while start:
    user_name = input("Enter your name: ")
    while True:
        try:
            user_bid = int(input("Numerical only: "))
            break
        except ValueError:
            print("Try again, this time numeric only: ")

    bidders[user_name] = user_bid
    print(list(bidders.items()))
    proceed = input("Another one to bid? Yes or No: ").lower()

    match proceed:
        case "yes":
            start = True
        case _:
            print(max(bidders.values()))
            print("Wrong either yes or no only")
            start = False
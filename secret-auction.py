def bidding_logic():
    bidders = {}

    def winner():
        bid_winner = max(bidders, key=bidders.get)
        print(f"The winner is {bid_winner} with a bid of {bidders[bid_winner]!r}")

    while True:
        bidding_logo = r"""
                             _ _ _ _ _ _ 
                            |           |
                            |  BIDDING  |
                            |_ _ _ _ _ _|
                                 | |
                                 | |
                                 | |
                                 S|_|
                   /   \
                   _   _
                ( '  .  ' )
               ____________
              |____________|
           """
        print(bidding_logo)

        user_name = input("Input your name: ")

        while True:
            try:
                user_bid = int(input("Enter your bid in numeric: "))
                break
            except ValueError:
                print("Nah uh numerics only!")

        bidders[user_name] = user_bid

        while True:
            proceed = input("Anybody to bid? Yes or No only: ").lower()
            match proceed:
                case "yes":
                    print("\n" * 20)
                    break
                case "no":
                    print("We're calculating who won the bid...")
                    rows = 5
                    return winner()
                case _:
                    print("Invalid input. Yes or no only.")

bidding_logic()
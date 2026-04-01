def bidding_logic():
    bidders = {}
    while True:
        bidding_logo = r"""
                             ___________
                            |           |
                            |  BIDDING  |
                            |___________|
                                  | |
                                  | |
                                  | |
                                  |_|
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
            proceed = input("Shall we proceed? Yes or No only: ").lower()
            match proceed:
                case "yes":
                    print("\n" * 20)
                    break
                case "no":
                    print("We're calculating who won the bid...")
                    winner = max(bidders, key=bidders.get)
                    print(f"The winner is {winner} with a bid of {bidders[winner]!r}")
                    return
                case _:
                    print("Invalid input. Please enter a number.")

bidding_logic()
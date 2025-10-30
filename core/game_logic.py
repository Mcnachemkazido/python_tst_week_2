from core.player_io import ask_player_action


def calculate_hand_value(hand: list[dict]) -> int:
    total_hand = 0
    for deck in hand:
        if deck["rank"] in "2345678910":
            total_hand += int(deck["rank"])
        elif deck["rank"] in "JQK":
            total_hand += 10
        elif deck["rank"] == "A":
            total_hand += 1
    return total_hand


def deal_two_each(deck: list[dict], player: dict, dealer: dict) -> None:
    card_1 = deck.pop()
    card_2 = deck.pop()
    card_3 = deck.pop()
    card_4 = deck.pop()
    player["hand"].append(card_1)
    player["hand"].append(card_2)
    dealer["hand"].append(card_3)
    dealer["hand"].append(card_4)
    print(f"total player: {calculate_hand_value(player["hand"])}\n"
          f"total dealer: {calculate_hand_value(dealer["hand"])}")


def dealer_play(deck: list[dict], dealer: dict) -> bool:
    while calculate_hand_value(dealer["hand"]) < 17:
        card = deck.pop()
        dealer["hand"].append(card)
    if calculate_hand_value(dealer["hand"]) > 21:
        print(" no good dealer lost")
        return False
    else:
        return True


def run_full_game(deck: list[dict], player: dict, dealer: dict) -> None:
    first_division = deal_two_each(deck, player, dealer)
    flag = True
    the_player_lost = False
    while flag:
        if ask_player_action() == "H":
            card = deck.pop()
            player["hand"].append(card)
            player_hand = calculate_hand_value(player["hand"])
            print(player_hand)
            if player_hand > 21:
                flag = False
                the_player_lost = True
                print("no good player lost")
        else:
            flag = False
    if not the_player_lost:
        status_dealer = dealer_play(deck,dealer)
        if status_dealer:
            calculation_player = calculate_hand_value(player["hand"])
            calculation_dealer = calculate_hand_value(dealer["hand"])
            if calculation_player >  calculation_dealer:
                print(f"player won, player:{ calculation_player} dealer:{ calculation_dealer}")
            elif calculation_player <  calculation_dealer:
                print(f"dealer won, player:{calculation_player} dealer:{calculation_dealer}")
            else:
                print(f"equal equal, player:{calculation_player} dealer:{calculation_dealer}")

















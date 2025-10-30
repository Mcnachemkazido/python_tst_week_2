import random


def build_standard_deck() -> list[dict]:
    list_deck = []
    suite = ["H","C","D","S"]
    rank = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "'K", "A"]
    for s in suite:
        for r in rank:
            deck = {"rank":r,"suite":s}
            list_deck.append(deck)

    return list_deck


def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
    for num in range(swaps):
        i = random.randint(0,len(deck)-1)
        deck_i = deck[i]
        flag = True
        while flag:
            j = random.randint(0, len(deck) - 1)
            if i != j:
                if deck_i["suite"] == "H" and j % 5 == 0:
                    flag = False
                elif deck_i["suite"] == "C" and j % 3 == 0:
                    flag = False
                elif deck_i["suite"] == "D" and j % 2 == 0:
                    flag = False
                elif deck_i["suite"] == "S" and j % 7 == 0:
                    flag = False
        deck[i],deck[j] =  deck[j],deck[i]
    return deck



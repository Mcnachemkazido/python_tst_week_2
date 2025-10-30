
def ask_player_action() -> str:
    flag = True
    while flag:
        user_input = input("s or h")
        if user_input in "shSH":
            flag = False
    return user_input.upper()



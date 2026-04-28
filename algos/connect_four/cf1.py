def who_is_winner(pieces_position_list):
    yellow = "Yellow"
    red = "Red"
    win = ["Yellow"*4, "Red"*4]
    columns = {"A":[], "B":[], "C":[], "D":[], "E":[], "F":[], "G":[]}
    for move in pieces_position_list:
        column = move[0]
        piece = move[2:]
        columns[column].append(piece)

    for column in columns.values():
        if win[0] in "".join(column):
            return yellow
        if win[1] in "".join(column):
            return red
        else: 
            pass
    ### 
    processed = [columns[key] for key in columns.keys()]
    if processed[0][0] == processed[1][1] == processed[2][2] == processed[3][3]:
        return processed[0][0]
    if processed[0][1] == processed[1][2] == processed[2][3] == processed[3][4]:
        return processed[0][1]
    if processed[0][-1] == processed[1][-2] == processed[2][-3] == processed[3][-4]:
        return processed[0][-1]
    if processed[0][-2] == processed[1][-3] == processed[2][-4] == processed[3][-5]:
        return processed[0][-2]


# if field[i][j] == field[i + 1][j - 1] == field[i + 2][j - 2] == field[i + 3][j - 3] and field[i][j] != '.':


a = ["C_Yellow", "E_Red", "G_Yellow", "B_Red", "D_Yellow", "B_Red", "B_Yellow", "G_Red", "C_Yellow", "C_Red", "D_Yellow", "F_Red", "E_Yellow", "A_Red", "A_Yellow", "G_Red", 
"A_Yellow", "F_Red", "F_Yellow", "D_Red", "B_Yellow", "E_Red", "D_Yellow", "A_Red", 
"G_Yellow", "D_Red", "D_Yellow", "C_Red"]

print(who_is_winner(a))
#who_is_winner(a)

#############################
# @test.describe("Fixed tests")
# def fixeds():
#     test.assert_equals(who_is_winner([ 
# "C_Yellow", "E_Red", "G_Yellow", "B_Red", "D_Yellow", "B_Red", "B_Yellow", "G_Red", "C_Yellow", "C_Red",
# "D_Yellow", "F_Red", "E_Yellow", "A_Red", "A_Yellow", "G_Red", "A_Yellow", "F_Red", "F_Yellow", "D_Red", 
# "B_Yellow", "E_Red", "D_Yellow", "A_Red", "G_Yellow", "D_Red", "D_Yellow", "C_Red"
# ]), "Yellow")

#     test.assert_equals(who_is_winner([
# "C_Yellow", "B_Red", "B_Yellow", "E_Red", "D_Yellow", "G_Red", "B_Yellow", "G_Red", "E_Yellow", "A_Red", 
# "G_Yellow", "C_Red", "A_Yellow", "A_Red", "D_Yellow", "B_Red", "G_Yellow", "A_Red", "F_Yellow", "B_Red", 
# "D_Yellow", "A_Red", "F_Yellow", "F_Red", "B_Yellow", "F_Red", "F_Yellow", "G_Red", "A_Yellow", "F_Red", 
# "C_Yellow", "C_Red", "G_Yellow", "C_Red", "D_Yellow", "D_Red", "E_Yellow", "D_Red", "E_Yellow", "C_Red", 
# "E_Yellow", "E_Red"
# ]), "Yellow")
    
#     test.assert_equals(who_is_winner([
# "F_Yellow", "G_Red", "D_Yellow", "C_Red", "A_Yellow", "A_Red", "E_Yellow", "D_Red", "D_Yellow", "F_Red", 
# "B_Yellow", "E_Red", "C_Yellow", "D_Red", "F_Yellow", "D_Red", "D_Yellow", "F_Red", "G_Yellow", "C_Red", 
# "F_Yellow", "E_Red", "A_Yellow", "A_Red", "C_Yellow", "B_Red", "E_Yellow", "C_Red", "E_Yellow", "G_Red", 
# "A_Yellow", "A_Red", "G_Yellow", "C_Red", "B_Yellow", "E_Red", "F_Yellow", "G_Red", "G_Yellow", "B_Red", 
# "B_Yellow", "B_Red"
# ]), "Red")

#     test.assert_equals(who_is_winner([
# "A_Yellow", "B_Red", "B_Yellow", "C_Red", "G_Yellow", "C_Red", "C_Yellow", "D_Red", "G_Yellow", "D_Red",
# "G_Yellow", "D_Red", "F_Yellow", "E_Red", "D_Yellow"
# ]), "Red")

#     test.assert_equals(who_is_winner([
# "A_Red", "B_Yellow", "A_Red", "B_Yellow", "A_Red", "B_Yellow", "G_Red", "B_Yellow"
# ]), "Yellow")

#     test.assert_equals(who_is_winner([ 
# "A_Red", "B_Yellow", "A_Red", "E_Yellow", "F_Red", "G_Yellow", "A_Red", "G_Yellow"
# ]), "Draw");


# ====== Column: A=value: {2: ['Red'], 1: ['Yellow'], 3: ['Yellow', 'Red']}
# ====== Column: B=value: {1: ['Red', 'Red', 'Yellow'], 2: ['Yellow']}
# ====== Column: C=value: {0: ['Yellow'], 2: ['Yellow'], 1: ['Red', 'Red']}
# ====== Column: D=value: {1: ['Yellow', 'Yellow', 'Yellow', 'Red'], 2: ['Red'], 4: ['Yellow']}
# ====== Column: E=value: {1: ['Red', 'Yellow'], 3: ['Red']}
# ====== Column: F=value: {2: ['Red'], 1: ['Red', 'Yellow']}
# ====== Column: G=value: {1: ['Yellow', 'Red', 'Red'], 2: ['Yellow']}
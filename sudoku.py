import random
import copy

def est_valide(grille, ligne, col, num):
    for x in range(9):
        if grille[ligne][x] == num:
            return False
            
    for x in range(9):
        if grille[x][col] == num:
            return False
            
    start_row = ligne - ligne % 3
    start_col = col - col % 3
    for i in range(3):
        for j in range(3):
            if grille[i + start_row][j + start_col] == num:
                return False
    return True

def remplir_grille(grille):
    for i in range(9):
        for j in range(9):
            if grille[i][j] == 0:
                nums = list(range(1, 10))
                random.shuffle(nums)
                for num in nums:
                    if est_valide(grille, i, j, num):
                        grille[i][j] = num
                        if remplir_grille(grille):
                            return True
                        grille[i][j] = 0
                return False
    return True

def genererLaGrille():
    sudoku = [[0 for _ in range(9)] for _ in range(9)]
    remplir_grille(sudoku)
    return sudoku

def retirer_cases(grille, difficulte=40):
    cases_videes = 0
    while cases_videes < difficulte:
        row = random.randint(0, 8)
        col = random.randint(0, 8)
        if grille[row][col] != 0:
            grille[row][col] = 0
            cases_videes += 1

def genererPuzzle(difficulte=40):
    puzzle=genererLaGrille()
    retirer_cases(puzzle, difficulte=difficulte) # On retire 40 cases
    return puzzle

import random
import copy
import numpy as np
from sudoku import genererPuzzle, est_valide

class Individu:
    def __init__(self, puzzle_initial):
        self.puzzle_initial = puzzle_initial
        self.grille = copy.deepcopy(puzzle_initial)
        self.note = None
        self.remplir_aleatoirement()

    def remplir_aleatoirement(self):
        for i in range(9):
            present = [x for x in self.puzzle_initial[i] if x != 0]
            manquants = [x for x in range(1, 10) if x not in present]
            random.shuffle(manquants)
            
            k = 0
            for j in range(9):
                if self.puzzle_initial[i][j] == 0:
                    self.grille[i][j] = manquants[k]
                    k += 1

    def fitness(self):
        if self.note is not None:
            return self.note
            
        erreurs = 0
        
        for j in range(9):
            col = [self.grille[i][j] for i in range(9)]
            erreurs += 9 - len(set(col)) # Si taille set < 9, il y a des doublons
            
        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                carre = []
                for i in range(3):
                    for j in range(3):
                        carre.append(self.grille[r+i][c+j])
                erreurs += 9 - len(set(carre))
                
        self.note = erreurs
        return erreurs

    def mutate(self, taux_mutation):
        if random.random() < taux_mutation:
            row = random.randint(0, 8)
            
            indices_modifiables = [j for j in range(9) if self.puzzle_initial[row][j] == 0]
            
            if len(indices_modifiables) >= 2:
                idx1, idx2 = random.sample(indices_modifiables, 2)
                
                self.grille[row][idx1], self.grille[row][idx2] = self.grille[row][idx2], self.grille[row][idx1]
                self.note = None # Reset fitness cache

def crossover(parent1, parent2):
    enfant = Individu(parent1.puzzle_initial)
    split = random.randint(1, 8)
    
    enfant.grille = parent1.grille[:split] + parent2.grille[split:]
    enfant.note = None
    return enfant

def selection_tournoi(population, k=3):
    combattants = random.sample(population, k)
    return min(combattants, key=lambda ind: ind.fitness())

def resoudre_sudoku_genetique(puzzle, taille_pop=1000, max_gen=1000, taux_mutation=0.1):
    population = [Individu(puzzle) for _ in range(taille_pop)]
    meilleur_absolu = min(population, key=lambda ind: ind.fitness())
    
    no_improve_count = 0
    
    print(f"Début de la résolution. Score initial: {meilleur_absolu.fitness()}")

    for gen in range(max_gen):
        population.sort(key=lambda ind: ind.fitness())
        meilleur_actuel = population[0]
        
        if meilleur_actuel.fitness() < meilleur_absolu.fitness():
            meilleur_absolu = copy.deepcopy(meilleur_actuel)
            no_improve_count = 0
            print(f"Gen {gen}: Nouveau record -> Erreurs: {meilleur_absolu.fitness()}")
        else:
            no_improve_count += 1
            
        if meilleur_absolu.fitness() == 0:
            print(f"\nSOLUTION TROUVÉE à la génération {gen} !")
            return meilleur_absolu.grille

        if no_improve_count > 100:
            print(f"Gen {gen}: Bloqué... Redémarrage partiel (Population renouvelée)")
            population = [Individu(puzzle) for _ in range(taille_pop)]
            population[0] = meilleur_absolu # On garde le champion
            no_improve_count = 0
            continue

        nouvelle_pop = population[:10]
        
        while len(nouvelle_pop) < taille_pop:
            p1 = selection_tournoi(population)
            p2 = selection_tournoi(population)
            enfant = crossover(p1, p2)
            enfant.mutate(taux_mutation)
            nouvelle_pop.append(enfant)
            
        population = nouvelle_pop
        
        if gen % 100 == 0:
            print(f"Gen {gen} | Meilleur score: {meilleur_actuel.fitness()}")

    return meilleur_absolu.grille

if __name__ == "__main__":
    puzzle = genererPuzzle(difficulte=40)
    
    print("Puzzle à résoudre :")
    for l in puzzle: print(l)
    print("-" * 20)
    
    solution = resoudre_sudoku_genetique(puzzle)
    
    print("-" * 20)
    print("Solution trouvée :")
    for l in solution: print(l)


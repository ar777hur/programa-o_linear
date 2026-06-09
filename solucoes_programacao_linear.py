
from pulp import *

def problema1():
    model = LpProblem("Confeitaria", LpMaximize)
    x1 = LpVariable("Bolo_Chocolate", lowBound=0)
    x2 = LpVariable("Bolo_Baunilha", lowBound=0)
    model += 20*x1 + 15*x2
    model += 2*x1 + x2 <= 20
    model += 3*x1 + 3*x2 <= 36
    model += x1 + 2*x2 <= 16
    model.solve()
    return value(x1), value(x2), value(model.objective)

def problema2():
    model = LpProblem("Marcenaria", LpMaximize)
    x1 = LpVariable("Mesas", lowBound=0)
    x2 = LpVariable("Cadeiras", lowBound=0)
    model += 50*x1 + 30*x2
    model += 5*x1 + 2*x2 <= 100
    model += 4*x1 + 2*x2 <= 60
    model += x1 + x2 <= 25
    model.solve()
    return value(x1), value(x2), value(model.objective)

def problema3():
    model = LpProblem("Brinquedos", LpMaximize)
    x1 = LpVariable("Carrinhos", lowBound=0)
    x2 = LpVariable("Bonecas", lowBound=0)
    model += 12*x1 + 10*x2
    model += 3*x1 + 2*x2 <= 60
    model += 2*x1 + x2 <= 40
    model += x1 + x2 <= 30
    model.solve()
    return value(x1), value(x2), value(model.objective)

def problema4():
    model = LpProblem("Bicicletas", LpMaximize)
    x1 = LpVariable("Montanha", lowBound=0)
    x2 = LpVariable("Passeio", lowBound=0)
    model += 80*x1 + 60*x2
    model += 2*x1 + x2 <= 20
    model += 3*x1 + 3*x2 <= 45
    model += x1 + x2 <= 12
    model.solve()
    return value(x1), value(x2), value(model.objective)

def problema5():
    model = LpProblem("Sucos", LpMaximize)
    x1 = LpVariable("Laranja", lowBound=0)
    x2 = LpVariable("Melancia", lowBound=0)
    model += 8*x1 + 6*x2
    model += 10*x1 + 2*x2 <= 100
    model += 5*x1 + 10*x2 <= 120
    model += x1 + x2 <= 20
    model.solve()
    return value(x1), value(x2), value(model.objective)

def problema6():
    model = LpProblem("Tintas", LpMaximize)
    x1 = LpVariable("Fachadas", lowBound=0)
    x2 = LpVariable("Interiores", lowBound=0)
    model += 10*x1 + 8*x2
    model += 6*x1 + 4*x2 <= 24
    model += x1 + 2*x2 <= 6
    model += x2 - x1 <= 1
    model += x2 <= 2
    model += x1 + x2 <= 5
    model.solve()
    return value(x1), value(x2), value(model.objective)

def problema7():
    model = LpProblem("Uniformes", LpMaximize)
    x1 = LpVariable("Futebol", lowBound=2)
    x2 = LpVariable("Basquete", lowBound=0)
    model += 40*x1 + 30*x2
    model += 3*x1 + 2*x2 <= 30
    model += 2*x1 + 3*x2 <= 24
    model += x1 + x2 <= 10
    model += x2 <= 6
    model.solve()
    return value(x1), value(x2), value(model.objective)

def problema8():
    model = LpProblem("Eletronicos", LpMaximize)
    x1 = LpVariable("Tablets", lowBound=0)
    x2 = LpVariable("Smartphones", lowBound=0)
    model += 100*x1 + 120*x2
    model += 4*x1 + 2*x2 <= 40
    model += x1 + 2*x2 <= 16
    model += x2 <= 2*x1
    model += x1 <= 8
    model += x1 + x2 >= 5
    model.solve()
    return value(x1), value(x2), value(model.objective)

def problema9():
    model = LpProblem("Moveis", LpMaximize)
    x1 = LpVariable("Armarios", lowBound=5)
    x2 = LpVariable("Estantes", lowBound=5)
    x3 = LpVariable("Gaveteiros", lowBound=5)
    model += 150*x1 + 100*x2 + 80*x3
    model += 10*x1 + 5*x2 + 4*x3 <= 200
    model += 6*x1 + 3*x2 + 2*x3 <= 120
    model += x1 <= 15
    model += x2 + x3 <= 30
    model.solve()
    return value(x1), value(x2), value(x3), value(model.objective)

def problema10():
    model = LpProblem("Dieta_Gado", LpMinimize)
    x1 = LpVariable("Milho", lowBound=0)
    x2 = LpVariable("Farelo_Soja", lowBound=0)
    x3 = LpVariable("Suplemento", lowBound=0)
    model += 2*x1 + 5*x2 + 12*x3
    model += 5*x1 + 20*x2 + 10*x3 >= 400
    model += 30*x1 + 10*x2 + 5*x3 >= 600
    model += x1 + x2 + x3 <= 100
    model += 9*x3 <= x1 + x2
    model += x1 >= 2*x2
    model.solve()
    return value(x1), value(x2), value(x3), value(model.objective)

if __name__ == "__main__":
    for i in range(1,11):
        print(f"Problema {i}:", globals()[f"problema{i}"]())

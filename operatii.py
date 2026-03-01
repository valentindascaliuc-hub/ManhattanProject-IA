from scipy.spatial import distance

def calcul_manhattan_manual(v1, v2):
    """
    Calculează distanța Manhattan manual.
    Formula: suma din |a_i - b_i|
    """
    return sum(abs(a - b) for a, b in zip(v1, v2))

def calcul_manhattan_scipy(v1, v2):
    """
    Calculează distanța Manhattan folosind cityblock din SciPy.
    """
    return distance.cityblock(v1, v2)

def citeste_vectori(cale_fisier):
    """
    Citește doi vectori dintr-un fișier text.
    Fiecare vector trebuie să fie pe o linie separată, cu spații între numere.
    """
    with open(cale_fisier, 'r') as f:
        linii = f.readlines()
        v1 = [float(x) for x in linii[0].split()]
        v2 = [float(x) for x in linii[1].split()]
    return v1, v2
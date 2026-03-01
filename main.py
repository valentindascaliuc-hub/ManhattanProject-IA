import operatii

def main():
    # Specificăm fișierul de intrare
    fisier = "input.txt"
    
    try:
        # Citire date
        v1, v2 = operatii.citeste_vectori(fisier)
        
        # Calcul manual
        dist_manual = operatii.calcul_manhattan_manual(v1, v2)
        
        # Calcul SciPy
        dist_scipy = operatii.calcul_manhattan_scipy(v1, v2)
        
        print(f"Rezultat Manual: {dist_manual}")
        print(f"Rezultat SciPy:  {dist_scipy}")
        
    except Exception as e:
        print(f"A apărut o eroare: {e}")

if __name__ == "__main__":
    main()
from utils.manual import manhattan_manual
from scipy.spatial.distance import cityblock

def main():
    print("MANHATTAN DISTANCE")
    v1 = []
    v2 = []
    
    with open("entry.txt", 'r') as f:
        linii = f.readlines()
        
    for x in linii[0].split():
        v1.append(int(x))
    for x in linii[1].split():
        v2.append(int(x))
    
    print(f"\nVector 1: {v1}")
    print(f"Vector 2: {v2}")

    dist_manual = manhattan_manual(v1, v2)
    print(f"Manual: {dist_manual}")

    dist_scipy = cityblock(v1, v2)
    print(f"SciPy:   {dist_scipy}")

    
   

if __name__ == "__main__":
    main()
def manhattan_manual(v1, v2):
    """
    Manually compute Manhattan distance
    """
    distanta = 0
    for i in range(len(v1)):
        distanta += abs(v1[i] - v2[i])
    return distanta


    

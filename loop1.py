rows = 5 
coloumns = 5 
for i in range(rows):
    for j in range(coloumns):
        if i == 2:
            print("*", end=" ")
        elif j == 2:
            print("*", end=" ")
        else:
            print("_", end=" ")
    print()
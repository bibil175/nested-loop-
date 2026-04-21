rows =5
coloumns =5
for i in range(rows):
    for j in range(coloumns):
        if i == 0 or i == 4:
            print("*", end=" ")
        elif j == 0 or j == coloumns -1:
            print("*", end=" ")
        else: 
            print("_", end=" ")
    print()
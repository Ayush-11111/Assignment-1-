rA= int(input("Enter rows of first matrix= "))
cA= int(input("Enter columns of first matrix= "))

rB= int(input("Enter rows of second matrix= "))
cB= int(input("Enter columns of second matrix= "))

if cA!=rB:
    print("Matrix multiplication is not possible")

else:
    A=[]
    print("Enter elements of first matrix: ")
    for i in range(rA):
        row=[]
        for j in range(cA):
            row.append(int(input()))
        A.append(row)

    B=[]
    print("Enter elements of second matrix: ")
    for i in range(rB):
        row=[]
        for j in range(cB):
            row.append(int(input()))
        B.append(row)

    Result=[]
    for i in range(rA): 
        row=[]
        for j in range(cB):
            row.append(0)
        Result.append(row)

    for i in range(rA):
        for j in range(cB):
            for k in range(cA):
                Result[i][j]+=A[i][k]*B[k][j]

    print("Resultant matrix is: ")
    for i in range(rA):
        for j in range(cB):
            print(Result[i][j],end=" ")
        print()    

A=[[1,2,5,3],
   [7,9,3,6],
   [9,3,6,8]]

B=[[7,9,2,5],
   [9,5,2,0],
   [4,57,35,32]]


result=[[0,0,0,0],
        [0,0,0,0],
        [0,0,0,0]]

for i in range(len(A)):
    for j in range(len(A[0])):
        result[i][j]=A[i][j]+B[i][j]
        
for i in result:
    print(i)
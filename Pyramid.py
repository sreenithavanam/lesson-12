#Type input
print("Half Pyramid Patterns of STars(*): ")
n = int(input("Enter the number of rows:"))
# outer loop to handle the number of rows
for i in range(n):
    # input loop to handle the number of columns
    for j in range(i+1):
        #display result
        print("* ", end = "")
    print()
        
#python program to print the star pattern based on the number of rows 
# get the number of rows from the user
n=int(input("enter the number of rows:"))
#outer loop for each row
for i in range (1,n+1):
    #inner loop of each coloumn in a row
    for j in range (i):
        print('*',end='')
       # after each row print a new line
    print()


# Multiplication table with while loop


a= int(input(" Enter the number of which you want the table of: "))
i = 1
while(i<11):
    print(f"{a} X {i} = {a*i}")
    i+=1
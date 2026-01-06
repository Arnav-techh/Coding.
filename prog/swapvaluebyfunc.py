f = int(input("Enter the first value : "))
s = int(input("Enter the second value : "))
t = int(input("Enter the third value : "))

def swap(f,s,t):
    f,s,t = s,t,f
    return f,s,t

f,s,t = swap(f,s,t)

print( "After Swapping the values will be.... ","\n","The first number is : ", f, "\n","The second number is : ", s, "\n","The third number is : ", t)
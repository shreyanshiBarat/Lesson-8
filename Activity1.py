# 1 ) Ask the user to enter a number and store it in 'n'.

n= int(input("Enter a  number"))

# 2 ) Set 'sum' to 0.
#  (This will store the running total.)

sum= 0

# 3 ) Use a 'for loop from 1 to 'n' ( inclusive):
#  - In each step, add the current value of 'i' to 'sum'.

for sum in range(1, n+1):
 m= sum + n

 print("\nsum,", sum)
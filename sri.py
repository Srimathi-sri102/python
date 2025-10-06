# Store even number between 1 to 100 in one tuple.
# keep only the values that is divisible by 3 or 5 

i=tuple(range(2,101,2))
print(i)
result=tuple(num for num in i if num%3==0 or num%5==0)
print(result)

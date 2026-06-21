n = int(input("Enter a number: "))

original = n
total = 0
reverse = 0

while n > 0:
    digit = n % 10
    
    total += digit
    
    reverse = reverse * 10 + digit
    
    n //= 10
if reverse==n:
    print("It is palindrome")
else:
    print("Not a palindrome")
print("Sum:", total)
print("Reverse of number:", reverse)
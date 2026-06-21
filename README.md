# 🔢 Number Analysis System using Loops

## 📌 Overview

This project is a simple yet powerful Python program that performs multiple operations on a given number using loops. It demonstrates core programming concepts such as iteration, digit extraction, and logical problem-solving.

---

## 🎯 Features

* ✅ Calculate **sum of digits**
* 🔄 Reverse a number
* 🔍 Check if the number is a **palindrome**
* ⚡ Efficient loop-based implementation

---

## 🛠️ Technologies Used

* Python (Core Concepts)
* Loops (`while`)
* Conditional Statements (`if-else`)

---

## 🚀 How It Works

1. User inputs a number
2. The program:

   * Extracts each digit using `%` and `//`
   * Calculates the sum of digits
   * Reverses the number
   * Compares original and reversed number to check palindrome

---

## 💻 Code

```python
n = int(input("Enter a number: "))

original = n
total = 0
reverse = 0

if n == 0:
    total = 0
    reverse = 0
else:
    while n > 0:
        digit = n % 10
        total += digit
        reverse = reverse * 10 + digit
        n //= 10

print("Sum:", total)
print("Reverse of number:", reverse)

if reverse == original:
    print("Palindrome: Yes")
else:
    print("Palindrome: No")
```

---

## 📊 Example Output

```
Enter a number: 121
Sum: 4
Reverse of number: 121
Palindrome: Yes
```

---

## 📈 Learning Outcomes

* Strong understanding of loops and number manipulation
* Improved logical thinking for interviews
* Hands-on practice with real-world coding patterns

---

## 🏁 Future Improvements

* Add Armstrong number check
* Extend to menu-driven system
* Handle negative numbers
* Convert into a reusable function/module

---

## 👨‍💻 Author

**Chandu Tummalapalli**

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub and keep learning!

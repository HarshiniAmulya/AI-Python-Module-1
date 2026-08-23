# Day 3 — Python Fundamentals

## 1. What is Python?
Python is a high-level, general-purpose programming language with readable syntax. It is widely used in AI, machine learning, data science, automation and software development.

## 2. print()
```python
print("Hello, World!")
```

## 3. Variables
Variables store values.

```python
name = "Harshini"
age = 19
percentage = 85.5
is_student = True
```

## 4. Basic Data Types
- `str` — text
- `int` — whole numbers
- `float` — decimal numbers
- `bool` — True or False

## 5. User Input
```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))
```

`input()` normally returns a string.

## 6. Type Conversion
```python
int("10")
float("10.5")
str(10)
```

## 7. Arithmetic Operators
`+`, `-`, `*`, `/`, `%`, `**`, `//`

## 8. Comparison Operators
`==`, `!=`, `>`, `<`, `>=`, `<=`

## 9. Conditional Statements
```python
marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")
```

Indentation is important in Python.

## 10. for Loop
```python
for i in range(1, 6):
    print(i)
```

## 11. while Loop
```python
i = 1

while i <= 5:
    print(i)
    i = i + 1
```

## 12. Key Takeaways
- Variables store values.
- Python has basic data types such as strings, integers, floats and booleans.
- `input()` accepts user input.
- Conditions are written using `if`, `elif` and `else`.
- `for` and `while` are used for repetition.
- Indentation matters in Python.

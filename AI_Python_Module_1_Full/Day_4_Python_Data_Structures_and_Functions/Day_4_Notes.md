# Day 4 — Python Data Structures & Functions

## 1. Lists

A list stores multiple values in an ordered and changeable collection.

```python
fruits = ["apple", "banana", "mango"]
print(fruits)
```

Access an item using its index:

```python
print(fruits[0])
```

Common operations:
- `append()` — add an item
- `remove()` — remove an item
- `pop()` — remove by position/end
- `sort()` — sort items
- `len()` — find the number of items

Example:

```python
numbers = [10, 20, 30]
numbers.append(40)
print(numbers)
```

## 2. Tuples

A tuple is an ordered collection that cannot normally be changed after creation.

```python
coordinates = (10, 20)
print(coordinates[0])
```

Tuples are useful when data should remain fixed.

## 3. Dictionaries

A dictionary stores data as key-value pairs.

```python
student = {
    "name": "Harshini",
    "age": 19,
    "branch": "CSE (AIML)"
}

print(student["name"])
```

Common operations:
- Add/update a key
- Access a value by key
- `keys()`
- `values()`
- `items()`

## 4. Sets

A set stores unique values and does not keep duplicate elements.

```python
numbers = {1, 2, 2, 3}
print(numbers)
```

The duplicate `2` is stored only once.

## 5. Strings

Strings are sequences of characters.

```python
text = "Python"
print(text.upper())
print(text.lower())
print(len(text))
```

## 6. Functions

A function is a reusable block of code.

```python
def greet():
    print("Hello!")

greet()
```

## 7. Parameters

Functions can receive values called parameters.

```python
def greet(name):
    print("Hello", name)

greet("Harshini")
```

## 8. Return Values

A function can return a result.

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

## 9. Why Functions Are Useful

Functions:
- Reduce repeated code
- Make programs easier to understand
- Make programs easier to test
- Allow code to be reused

## 10. Key Takeaways

- Lists are ordered and changeable.
- Tuples are ordered and generally immutable.
- Dictionaries store key-value pairs.
- Sets store unique values.
- Strings contain text.
- Functions allow reusable blocks of code.
- Parameters pass data into functions.
- `return` sends a result back from a function.

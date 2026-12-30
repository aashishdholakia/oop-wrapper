# OOP Wrapper

A Python project for practising Object-Oriented Programming (OOP) with the wrapper pattern.

## What is a wrapper?

A wrapper is a class that holds another object and controls how it is used. It can add behaviour, such as validation or logging, without changing the original class.

## OOP concepts involved

- **Class and object:** a class is a blueprint, and an object is an instance of it.
- **Encapsulation:** data is kept inside the class and accessed through methods.
- **Composition:** the wrapper contains the object it wraps.
- **Delegation:** the wrapper passes work on to the wrapped object.

## Example

This is a general illustration of the pattern.

```pythong
class Greeter:
    def greet(self, name):
        return f"Hello, {name}"


class LoggingWrapper:
    def __init__(self, wrapped):
        self._wrapped = wrapped

    def greet(self, name):
        print("Calling greet()")
        return self._wrapped.greet(name)


greeter = LoggingWrapper(Greeter())
print(greeter.greet("Asha"))
```

Output:

```
Calling greet()
Hello, Asha
```

## Requirements

- Python 3.6 or later

## How to run

```bash
python oop.wrapper.py
```

## Project structure

```
.
├── oop.wrapper.py
└── README.md
```

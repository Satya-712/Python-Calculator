import math

class Calculator:
    """Class to handle all mathematical calculations."""
    
    def add(self, a, b): return a + b
    def subtract(self, a, b): return a - b
    def multiply(self, a, b): return a * b
    def divide(self, a, b): 
        if b == 0: raise ValueError("Cannot divide by zero.")
        return a / b
    def modulus(self, a, b): return a % b
    def floor_division(self, a, b): return a // b
    def exponent(self, a, b): return a ** b
    def square_root(self, a): 
        if a < 0: raise ValueError("Cannot take square root of negative number.")
        return math.sqrt(a)
    def percentage(self, a, b): return (a / b) * 100
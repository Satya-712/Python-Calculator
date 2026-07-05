from colorama import Fore, Style

def get_number(prompt):
    """Validates that user input is a number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print(f"{Fore.RED}Invalid input! Please enter a numeric value.{Style.RESET_ALL}")

def print_result(result):
    print(f"{Fore.GREEN}Result: {result}{Style.RESET_ALL}")
from calculator import Calculator
from utils import get_number, print_result
from colorama import init, Fore, Style

init(autoreset=True)

def main():
    calc = Calculator()
    while True:
        print(f"\n{Fore.CYAN}--- PROFESSIONAL CALCULATOR ---")
        options = ["1. Add", "2. Sub", "3. Mult", "4. Div", "5. Mod", "6. Floor", "7. Exp", "8. Sqrt", "9. Perc", "10. Exit"]
        for opt in options: print(opt)
        
        choice = input("Select an option: ")
        if choice == '10': break
        
        try:
            if choice in ['1', '2', '3', '4', '5', '6', '7', '9']:
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")
                if choice == '1': print_result(calc.add(a, b))
                elif choice == '2': print_result(calc.subtract(a, b))
                elif choice == '3': print_result(calc.multiply(a, b))
                elif choice == '4': print_result(calc.divide(a, b))
                elif choice == '5': print_result(calc.modulus(a, b))
                elif choice == '6': print_result(calc.floor_division(a, b))
                elif choice == '7': print_result(calc.exponent(a, b))
                elif choice == '9': print_result(calc.percentage(a, b))
            elif choice == '8':
                a = get_number("Enter number: ")
                print_result(calc.square_root(a))
            else:
                print(f"{Fore.RED}Invalid Choice!{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
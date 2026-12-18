
from app import (
    add, subtract, multiply, divide, modulus, power,
    square_root, cube_root, factorial, logarithm,
    natural_log, absolute, sine, cosine, tangent,
    inverse_sine, inverse_cosine, inverse_tangent
)

def run_calculator():
    operations = {
        "1": ("Addition", add, 2),
        "2": ("Subtraction", subtract, 2),
        "3": ("Multiplication", multiply, 2),
        "4": ("Division", divide, 2),
        "5": ("Modulus", modulus, 2),
        "6": ("Power", power, 2),
        "7": ("Square Root", square_root, 1),
        "8": ("Cube Root", cube_root, 1),
        "9": ("Factorial", factorial, 1),
        "10": ("Logarithm (base 10)", logarithm, 1),
        "11": ("Natural Logarithm", natural_log, 1),
        "12": ("Absolute Value", absolute, 1),
        "13": ("Sine", sine, 1),
        "14": ("Cosine", cosine, 1),
        "15": ("Tangent", tangent, 1),
        "16": ("Inverse Sine", inverse_sine, 1),
        "17": ("Inverse Cosine", inverse_cosine, 1),
        "18": ("Inverse Tangent", inverse_tangent, 1)
    }

    while True:
        print("\n===== SCIENTIFIC CALCULATOR =====")

        for key, (name, _, _) in operations.items():
            print(f"{key}. {name}")

        print("0. Exit")

        choice = input("\nSelect an operation: ").strip()

        if choice == "0":
            print("Thank you for using the calculator!")
            break

        if choice not in operations:
            print("Invalid choice. Please try again.")
            continue

        name, function, count = operations[choice]

        try:
            values = []

            for i in range(count):
                value = float(input(f"Enter value {i + 1}: "))
                values.append(value)

            if choice == "9":
                if not values[0].is_integer():
                    raise ValueError("Factorial requires an integer")
                values[0] = int(values[0])

            result = function(*values)
            print(f"{name} Result: {result}")

        except ValueError as error:
            print("Error:", error)

        except OverflowError:
            print("Error: Result is too large.")

        except Exception as error:
            print("Unexpected error:", error)

if __name__ == "__main__":
    run_calculator()

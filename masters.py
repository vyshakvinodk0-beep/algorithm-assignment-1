import re
import math

def extract_parameters(recurrence):
    
    # Extract a and b
    match = re.search(r'T\(n\)\s*=\s*(\d+)T\(n/(\d+)\)\s*\+\s*(.*)', recurrence)
    
    if match:
        a = int(match.group(1))
        b = int(match.group(2))
        f = match.group(3)
    else:
        print("Invalid recurrence format")
        return None
    
    return a, b, f


def get_power_of_n(f):
    
    if "n^" in f:
        power = int(f.split("^")[1])
    elif "n" in f:
        power = 1
    else:
        power = 0
    
    return power


def master_theorem(a, b, f_power):
    
    log_value = math.log(a, b)

    if f_power < log_value:
        case = "Case 1"
        complexity = f"Theta(n^{log_value:.2f})"
        
    elif f_power == log_value:
        case = "Case 2"
        complexity = f"Theta(n^{f_power} log n)"
        
    else:
        case = "Case 3"
        complexity = f"Theta(n^{f_power})"

    return log_value, case, complexity


def main():
    
    recurrence = input("Enter recurrence (Example: T(n)=3T(n/3)+n^2): ")

    params = extract_parameters(recurrence)

    if params:
        a, b, f = params
        f_power = get_power_of_n(f)

        log_value, case, complexity = master_theorem(a, b, f_power)

        output = f"""
Recurrence: {recurrence}

Extracted Parameters:
a = {a}
b = {b}
f(n) = {f}

Computed Value:
n^(log_b a) = n^{log_value:.2f}

Applicable Master Theorem Case:
{case}

Time Complexity:
T(n) = {complexity}
"""

        print(output)

        with open("master_theorem_solver_output.txt", "w") as file:
            file.write(output)

        print("Output saved to master_theorem_solver_output.txt")


if __name__ == "__main__":
    main()
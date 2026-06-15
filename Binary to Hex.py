def binary_to_hexadecimal(binary_value):
    """
    Convert binary to hexadecimal.
    
    Step 1: Convert binary string to decimal using int(binary_value, 2)
    Step 2: Convert decimal to hexadecimal using hex()
    """
    decimal_value = int(binary_value, 2)
    hexadecimal_value = hex(decimal_value)
    
    return hexadecimal_value

def main():
    try:
        binary_value = input("Enter a binary number: ")
        hexadecimal_value = binary_to_hexadecimal(binary_value)
        print(f"{binary_value} in binary is equal to {hexadecimal_value} in hexadecimal.")
        
    except ValueError:
        print("Please enter a valid binary number using only 0s and 1s.")
        
if __name__ == "__main__":
    main()

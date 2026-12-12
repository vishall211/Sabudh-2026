def print_strings(chars, k, current=""):
    if len(current) == k:
        print(current)
        return

    # Add each character until the required length is reached
    for ch in chars:
        print_strings(chars, k, current + ch)


chars = input("\nEnter characters separated by space : ").split()
k = int(input("Enter the length: "))

print("\nPossible strings :")
print_strings(chars, k)
print("\n")
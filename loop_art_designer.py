print("=== Loop Art Designer ===")

rows = int(input("Enter the number of rows: "))
star = input("Choose a symbol: ")

print("Your Loop Art:")

for i in range(rows):
    for j in range(i + 1):
        print(star, end=" ")
    print()

print("Your art is complete!")
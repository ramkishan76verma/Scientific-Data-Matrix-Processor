print("SCIENTIFIC DATA MATRIX PROCESSOR")
print("--------------------------------")

# Taking matrix dimensions
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

# Input First Matrix
print("\nEnter First Matrix:")
print("Enter each row with spaces between elements.")

matrix1 = []

for i in range(rows):
    while True:
        try:
            row = list(map(int, input(f"Enter row {i + 1}: ").split()))

            if len(row) == cols:
                matrix1.append(row)
                break
            else:
                print("Please enter exactly", cols, "elements.")

        except ValueError:
            print("Please enter integers only.")

# Input Second Matrix
print("\nEnter Second Matrix:")

matrix2 = []

for i in range(rows):
    while True:
        try:
            row = list(map(int, input(f"Enter row {i + 1}: ").split()))

            if len(row) == cols:
                matrix2.append(row)
                break
            else:
                print("Please enter exactly", cols, "elements.")

        except ValueError:
            print("Please enter integers only.")

# Display Matrices
print("\nFirst Matrix:")
for row in matrix1:
    print(row)

print("\nSecond Matrix:")
for row in matrix2:
    print(row)


# Sparse Matrix Representation
def sparse_matrix(matrix):
    sparse = []

    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] != 0:
                sparse.append([i, j, matrix[i][j]])

    print("\nRow  Column  Value")

    for item in sparse:
        print(item[0], "   ", item[1], "    ", item[2])

    print("Total Non-Zero Elements:", len(sparse))
    print("Total Zero Elements:",
          len(matrix) * len(matrix[0]) - len(sparse))


# Matrix Addition
def add_matrices(matrix1, matrix2):
    result = []

    for i in range(len(matrix1)):
        row = []

        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] + matrix2[i][j])

        result.append(row)

    print("\nMatrix Addition Result:")
    for row in result:
        print(row)


# Matrix Transpose
def transpose_matrix(matrix):
    transpose = []

    for j in range(len(matrix[0])):
        row = []

        for i in range(len(matrix)):
            row.append(matrix[i][j])

        transpose.append(row)

    for row in transpose:
        print(row)


# Main Menu
while True:

    print("\n========== MAIN MENU ==========")
    print("1. Sparse Matrix Representation")
    print("2. Matrix Addition")
    print("3. Transpose First Matrix")
    print("4. Transpose Second Matrix")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        print("\nSparse Representation of First Matrix:")
        sparse_matrix(matrix1)

        print("\nSparse Representation of Second Matrix:")
        sparse_matrix(matrix2)

    elif choice == "2":
        add_matrices(matrix1, matrix2)

    elif choice == "3":
        print("\nTranspose of First Matrix:")
        transpose_matrix(matrix1)

    elif choice == "4":
        print("\nTranspose of Second Matrix:")
        transpose_matrix(matrix2)

    elif choice == "5":
        print("\nThank you for using Scientific Data Matrix Processor!")
        break

    else:
        print("\nInvalid choice! Please try again.")

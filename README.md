
# Scientific Data Matrix Processor

## Project Overview
Scientific Data Matrix Processor is a console-based Python application designed to perform basic matrix operations.

The project allows users to enter two matrices and perform Sparse Matrix Representation, Matrix Addition, and Matrix Transpose.

It uses Python lists, loops, functions, and conditional statements. No GUI or Object-Oriented Programming (OOP) concepts are used.

## Features

1. **Sparse Matrix Representation**
   - Displays only non-zero elements.
   - Stores each non-zero element with its row index, column index, and value.
   - Displays the total number of zero and non-zero elements.

2. **Matrix Addition**
   - Adds corresponding elements of two matrices.
   - Displays the resulting matrix.

3. **Matrix Transpose**
   - Converts rows into columns and columns into rows.
   - Supports both the first and second matrices.

4. **Menu-Driven Interface**
   - Allows users to select operations.
   - Provides an option to exit the program.

5. **Input Validation**
   - Accepts multiple elements in a row separated by spaces.
   - Checks whether the correct number of elements is entered.
   - Handles invalid non-integer input.

## Technologies Used

- Programming Language: Python
- Interface: Command Line / Console
- Data Structure: 2D Lists
- Concepts: Loops, Functions, Conditional Statements, Exception Handling

## DSA Concepts Implemented

- Two-Dimensional Arrays (Lists)
- Sparse Matrix Representation
- Matrix Traversal
- Matrix Addition
- Matrix Transpose

## How to Run the Project

### Step 1: Install Python
Download and install Python from:
https://www.python.org/downloads/

### Step 2: Download the Project
Clone the repository:

```bash
git clone <repository-url>
```

Or download the project files directly.

### Step 3: Open the Project Folder
Open the folder in VS Code or any Python-supported editor.

### Step 4: Run the Program

```bash
python main.py
```

## How to Use

1. Enter the number of rows and columns.
2. Enter each row of the first matrix using spaces between elements.
3. Enter each row of the second matrix in the same way.
4. Select an operation from the main menu.

### Main Menu

```text
========== MAIN MENU ==========

1. Sparse Matrix Representation
2. Matrix Addition
3. Transpose First Matrix
4. Transpose Second Matrix
5. Exit
```

## Sample Input

```text
Enter number of rows: 2
Enter number of columns: 3

Enter First Matrix:
Enter row 1: 1 0 3
Enter row 2: 0 5 0

Enter Second Matrix:
Enter row 1: 2 4 6
Enter row 2: 1 3 5
```

## Time Complexity

Let R represent the number of rows and C represent the number of columns.

| Operation | Time Complexity |
|---|---|
| Sparse Matrix Representation | O(R × C) |
| Matrix Addition | O(R × C) |
| Matrix Transpose | O(R × C) |

## Project Structure

```text
Scientific-Data-Matrix-Processor/
│
├── main.py
└── README.md
```

## Applications

- Scientific and mathematical calculations
- Basic data processing
- Understanding matrix operations
- Learning Data Structures and Algorithms
- Introduction to matrix-based computation

## Limitations

- The program works with integer values.
- Both matrices must have the same dimensions for addition.
- The program is console-based and does not include a graphical interface.

## Future Improvements

- Add support for multiplication of matrices.
- Add more matrix operations.
- Improve input validation for matrix dimensions.
- Add support for decimal values.

## Conclusion

Scientific Data Matrix Processor demonstrates basic matrix operations using Python and fundamental Data Structures and Algorithms concepts.

The project provides a simple, interactive, and beginner-friendly way to understand sparse matrix representation, matrix addition, and matrix transpose.

---

**Developed by:** Ram Kishan Verma  
**Branch:** Artificial Intelligence and Data Science  
**Project:** Scientific Data Matrix Processor

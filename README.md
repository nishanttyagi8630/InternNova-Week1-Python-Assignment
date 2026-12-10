🐍 InternNova Week 1 — Python Fundamentals for Data Analytics

<p align="center">
  <strong>A Practical Python Programming Assignment</strong>
  <br>
  Data Analytics Internship Program @ InternNova
</p><p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/IDE-VS%20Code-blue?logo=visualstudiocode&logoColor=white" alt="VS Code">
  <img src="https://img.shields.io/badge/Domain-Data%20Analytics-green" alt="Data Analytics">
  <img src="https://img.shields.io/badge/Week-01-orange" alt="Week 1">
  <img src="https://img.shields.io/badge/Status-Completed-success" alt="Completed">
</p>---

📌 Project Overview

InternNova Week 1 — Python Fundamentals for Data Analytics is a collection of hands-on Python programs developed as part of the Data Analytics Internship Program at InternNova.

Built from scratch using Python 3 and Visual Studio Code, this assignment focuses on developing a strong foundation in Python programming through practical, beginner-friendly exercises.

The repository covers essential programming concepts, including input/output operations, variables and data types, arithmetic operators, conditional statements, loops, functions, data collections, file handling, and a menu-driven Student Record Management System.

🎯 Learning Objectives

- Understand Python syntax and fundamental programming concepts.
- Work with variables, data types, operators, and user input.
- Implement decision-making statements, loops, and reusable functions.
- Manipulate strings and built-in data structures.
- Perform basic file operations using Python.
- Develop a practical console-based application using lists and dictionaries.

---

📚 Assignment Modules & Tasks

💻 Task 1: Python Basics

File: "Task_1_Basics/task1_basics.py"

Introduces the fundamentals of Python input and output.

Key Features

- Displays a welcome banner for the internship program.
- Accepts user details dynamically using "input()".
- Collects Name, College Name, and Branch.
- Formats and displays the collected information using Python f-strings.

Concepts Covered: "print()", "input()", variables, and f-strings.

---

📊 Task 2: Variables & Data Types

File: "Task_2_Data_Types/task2_datatypes.py"

Demonstrates the declaration and initialization of Python's fundamental data types.

Key Features

- Creates variables using Integer ("int"), Float ("float"), String ("str"), and Boolean ("bool") data types.
- Uses the built-in "type()" function to identify each variable's data type.
- Displays the variables and their corresponding types.

Concepts Covered: Variables, data types, and the "type()" function.

---

🧮 Task 3: Arithmetic Calculator

File: "Task_3_Operators/task3_operators.py"

Implements a basic calculator that performs arithmetic operations on two user-provided numbers.

Key Features

- Accepts two numeric inputs using "float()".
- Performs addition ("+"), subtraction ("-"), multiplication ("*"), division ("/"), and modulus ("%").
- Uses conditional "if-else" logic to prevent division-by-zero errors.

Concepts Covered: Arithmetic operators, numeric input, and conditional error handling.

---

🎯 Task 4: Conditional Grading System

File: "Task_4_Conditions/task4_conditions.py"

Evaluates student marks and assigns grades using conditional statements.

Grading Criteria

Marks| Grade
90 and above| Grade A
75–89| Grade B
60–74| Grade C
Below 60| Fail

Key Features

- Accepts marks entered by the user.
- Uses "if", "elif", and "else" statements to determine the grade.
- Displays the appropriate result based on the entered marks.

Concepts Covered: Conditional statements and decision-making logic.

---

🔄 Task 5: Iteration & Loops

File: "Task_5_Loops/task5_loops.py"

Explores iteration through practical examples using Python's "for" and "while" loops.

Key Features

- Number Series: Prints numbers from 1 to 20 using a "for" loop and "range()".
- Multiplication Table: Generates a multiplication table from 1 to 10 for any user-entered number.
- Even Number Filter: Prints even numbers from 1 to 50 using a "while" loop.

Concepts Covered: Loops, "range()", iteration, and conditional checks.

---

⚙️ Task 6: Modular Functions

File: "Task_6_Functions/task6_functions.py"

Demonstrates how user-defined functions make code reusable, organized, and easier to maintain.

Key Features

- Defines reusable functions using the "def" keyword.
- Uses parameters and "return" statements.
- Implements "find_square(num)" to calculate and return the square of a number.
- Implements "find_average(a, b, c)" to calculate and return the average of three numbers.

Concepts Covered: Functions, parameters, return values, and code reusability.

---

📦 Task 7: Strings & Data Collections

File: "Task_7_Collections/task7_collections.py"

Demonstrates string manipulation and the use of Python's built-in collection types.

Key Features

- String Manipulation: Uses "upper()", "lower()", "replace()", and "find()".
- Lists: Performs dynamic updates using "append()", "remove()", and "sort()".
- Tuples: Creates an immutable tuple and accesses elements using indexing.
- Dictionaries: Stores and retrieves structured student details using key-value pairs.
- Sets: Manages unique elements using "add()" and "remove()".

Concepts Covered: Strings, lists, tuples, dictionaries, sets, and built-in methods.

---

📂 Task 8: File Handling

File: "Task_8_File_Handling/task8_file_handling.py"

Introduces basic file operations using Python's built-in file handling capabilities.

Key Features

- Uses the "with open()" context manager to work with files.
- Creates a text file named "my_intro.txt" in write mode (""w"").
- Writes a personal introduction into the file.
- Reopens the file in read mode (""r"") and displays its contents in the terminal.

Concepts Covered: File creation, reading, writing, file modes, and context managers.

---

🎓 Task 9: Student Record Management System

File: "Task_9_Student_Management/task9_student_management.py"

A menu-driven console application that demonstrates how Python data structures and control flow can be combined to manage student records.

Key Features

- Add New Student: Stores a student's Name, Roll Number, and Marks as a dictionary inside a master list.
- Display All Records: Iterates through the collection and displays all stored student profiles.
- Search by Name: Performs case-insensitive searches using ".lower()".
- Delete Student Record: Searches for a student's entry and removes the matching record from the system.
- Interactive Menu: Uses a "while True" loop to provide repeated menu-based operations.

Concepts Covered: Lists, dictionaries, loops, conditional statements, searching, and record management.

Mini Project Goal: Apply fundamental Python concepts to build a practical, interactive console application.

---

📁 Repository Structure

InternNova-Week1-Python-Assignment/
│
├── Task_1_Basics/
│   └── task1_basics.py
│
├── Task_2_Data_Types/
│   └── task2_datatypes.py
│
├── Task_3_Operators/
│   └── task3_operators.py
│
├── Task_4_Conditions/
│   └── task4_conditions.py
│
├── Task_5_Loops/
│   └── task5_loops.py
│
├── Task_6_Functions/
│   └── task6_functions.py
│
├── Task_7_Collections/
│   └── task7_collections.py
│
├── Task_8_File_Handling/
│   └── task8_file_handling.py
│
├── Task_9_Student_Management/
│   └── task9_student_management.py
│
└── README.md

Note: The structure above represents the expected organization based on the assignment modules. Adjust the filenames or folders if your actual repository differs.

---

🛠️ Tech Stack & Development Environment

Technology| Purpose
Python 3| Programming language
Visual Studio Code| Code editor
Windows PowerShell| Command-line execution
Git & GitHub| Version control and source code hosting

---

🚀 How to Run Locally

Follow these steps to run the assignment programs on your local machine.

Step 1: Install Python

Download and install Python 3 from the official website:

"Download Python" (https://www.python.org/downloads/)

Verify the installation:

python --version

Step 2: Clone the Repository

git clone https://github.com/nishanttyagi0530/InternNova-Week1-Python-Assignment.git

Step 3: Navigate to the Project Directory

cd InternNova-Week1-Python-Assignment

Step 4: Run Any Assignment Task

For example, run the Student Record Management System:

python Task_9_Student_Management/task9_student_management.py

You can execute any other task by providing its corresponding file path.

Example:

python Task_1_Basics/task1_basics.py

Step 5: Interact with the Program

Follow the prompts displayed in the terminal and enter the requested information to explore each program's functionality.

---

💡 Skills Demonstrated

- Python Programming Fundamentals
- Variables and Data Types
- Input/Output Operations
- Arithmetic Operators
- Conditional Logic
- Loops and Iteration
- User-Defined Functions
- String Manipulation
- Lists, Tuples, Dictionaries, and Sets
- File Handling
- Basic Data Management
- Problem-Solving and Logical Thinking
- Console Application Development
- Git and GitHub Fundamentals

---

👨‍💻 Author

Nishant Tyagi

- Degree: B.Tech — Computer Science Engineering (CSE)
- College: Sanskar College of Engineering and Technology (SCET), Ghaziabad
- Role: Data Analytics Intern @ InternNova

🔗 Connect & Explore

- GitHub: "nishanttyagi0530" (https://github.com/nishanttyagi0530)
- Repository: "InternNova Week 1 — Python Assignment" (https://github.com/nishanttyagi0530/InternNova-Week1-Python-Assignment)

---

🙌 Acknowledgements

Thanks to InternNova for providing the opportunity to strengthen Python programming fundamentals through practical assignments as part of the Data Analytics Internship Program.

---

<p align="center">
  <strong>Built with Python 🐍 | Learning by Doing 🚀</strong>
  <br>
  <em>InternNova Week 1 — Python Fundamentals for Data Analytics</em>
</p>

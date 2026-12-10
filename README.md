InternNova Week 1 Assignment – Python Fundamentals for Data Analytics

Hello! I am Nishant Tyagi, currently pursuing Computer Science Engineering (CSE) at Sanskar College of Engineering and Technology (SCET), Ghaziabad.
This repository contains my complete Week 1 practical assignment for the Data Analytics Internship at InternNova. The main goal of this first week was to build a strong foundation in core Python programming concepts before moving on to advanced Data Analytics libraries in the upcoming weeks.
I have written, tested, and debugged every single Python program in this repository from scratch on my local machine using VS Code.

Repository Structure

All tasks are organized into separate folders along with a dedicated folder for terminal output screenshots:
Show Code
Download diagram SVG

Detailed Breakdown of Tasks


1. Python Basics (Task_1_Basics/task1_basics.py)

• Objective: Learn basic input and output operations in Python.
• What it does: Displays a welcome message, takes the user's Name, College Name, and Branch using input(), and prints the collected details in a clean format using f-strings.

2. Variables & Data Types (Task_2_Data_Types/task2_datatypes.py)

• Objective: Understand how Python stores different types of data.
• What it does: Declares four variables—Integer (int), Float (float), String (str), and Boolean (bool)—and displays their values alongside their data types using the type() function.

3. Arithmetic Operators (Task_3_Operators/task3_operators.py)

• Objective: Perform mathematical operations on user input.
• What it does: Acts as a simple calculator that takes two float numbers and performs Addition (+), Subtraction (-), Multiplication (*), Division (/), and Modulus (%). It also includes an if-else condition to handle division by zero safely.

4. Conditional Statements (Task_4_Conditions/task4_conditions.py)

• Objective: Implement decision-making logic in programs.
• What it does: Takes student marks as input and evaluates the grade (Grade A for 90+, Grade B for 75–89, Grade C for 60–74, and Fail for below 60) using if, elif, and else blocks.

5. Loops (Task_5_Loops/task5_loops.py)

• Objective: Automate repetitive tasks using loops.
• What it does:
	• Prints numbers from 1 to 20 using a for loop.
	• Generates the multiplication table (1 to 10) for any number entered by the user.
	• Prints all even numbers between 1 and 50 using a while loop.

6. Functions (Task_6_Functions/task6_functions.py)

• Objective: Write modular and reusable blocks of code.
• What it does: Defines two custom functions using the def keyword and return statement—one to find the square of a number and another to compute the average of three numbers entered by the user.

7. Strings & Collections (Task_7_Collections/task7_collections.py)

• Objective: Work with Python's built-in data structures and string methods.
• What it does:
	• Strings: Demonstrates upper(), lower(), replace(), and find().
	• Lists: Demonstrates adding (append()), deleting (remove()), and sorting (sort()) items.
	• Tuples: Shows tuple creation and accessing elements through indexing.
	• Dictionaries: Stores and retrieves student information using key-value pairs.
	• Sets: Demonstrates adding (add()) and removing (remove()) unique items.

8. Basic File Handling (Task_8_File_Handling/task8_file_handling.py)

• Objective: Read from and write to external files using Python.
• What it does: Uses the with open() statement in write mode ("w") to create a text file (my_intro.txt) containing my short introduction, and then reopens it in read mode ("r") to display the saved text in the terminal.

9. Mini Project: Student Record Management System (Task_9_Student_Management/task9_student_management.py)

• Objective: Combine multiple Python concepts into a practical console application.
• What it does: A menu-driven program built using a while True loop, Lists, and Dictionaries with the following features:
	1. Add Student: Add a new student's Name, Roll Number, and Marks.
	2. Display All Students: View all currently stored student records.
	3. Search Student by Name: Case-insensitive search to find a specific student's details.
	4. Delete Student Record: Remove a student's record from the list by name.
	5. Exit: Cleanly exit the application.

Key Learnings from Week 1

• Writing clean, readable Python syntax and understanding proper indentation.
• Handling user inputs and typecasting (int, float, str) without runtime errors.
• Choosing the right data structure (List vs. Tuple vs. Dictionary vs. Set) depending on the problem.
• Structuring a complete menu-driven mini-project from scratch.

How to Run These Programs Locally

1. Make sure Python 3 is installed on your system.
2. Clone or download this repository to your computer.
3. Open the folder in VS Code or any terminal.
4. Run any task file using:bash
python Task_1_Basics/task1_basics.py
Use code with caution.
(Replace the folder and file name with whichever task you want to execute).

Tech Stack & Tools

• Programming Language: Python 3
• IDE / Editor: Visual Studio Code (VS Code)
• Version Control: GitHub

#------------- String Operations -------------#
print("--- A. String Operations ---")
text = "Hello InternNova"
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Replace:", text.replace("InternNova", "Python"))
print("Find 'Nova':", text.find("Nova"))

#------------- List Operations -------------#
print("\n--- B. List Operations ---")
marks = [85, 70, 95]
marks.append(80)
marks.remove(70)
marks.sort()
print("Updated Sorted List:", marks)

#------------- Tuple Creation & Indexing -------------#
print("\n--- C. Tuple Operations ---")
subjects = ("Python", "SQL", "Excel")
print("Tuple:", subjects)
print("First Subject (Index 0):", subjects[0])

#------------- Dictionary -------------#
print("\n--- D. Dictionary ---")
student = {"Name": "Nishant Tyagi", "College": "SCET", "Branch": "CSE"}
print("Student Info:", student)
print("Student Name:", student["Name"])

#------------- Set Operations -------------#
print("\n--- E. Set Operations ---")
skills = {"Python", "Excel"}
skills.add("PowerBI")
skills.remove("Excel")
print("Updated Set:", skills)
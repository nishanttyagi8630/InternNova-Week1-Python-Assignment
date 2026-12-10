#---------- File create karke usmein introduction likhna ("w" mode) ----------#

with open("Task_8_File_Handling/my_intro.txt", "w") as file:
    file.write("Hello! My name is Nishant Tyagi.\n")
    file.write("I am pursuing CSE from SCET.\n")
    file.write("Currently doing Data Analytics Internship at InternNova.")

print("File created and introduction saved successfully!\n")

#---------- File ko read karke screen par dikhana ("r" mode) ----------#

with open("Task_8_File_Handling/my_intro.txt", "r") as file:
    content = file.read()
    print("--- File Content ---")
    print(content)

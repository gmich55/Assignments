file = open("data.txt", "r")
total_words = 0
for line in file:
    words = line.split()
    total_words = total_words + len(words)
file.close()
print("Words:", total_words)

file = open("data.txt", "r")
text = file.read()
file.close()
print("Characters:", len(text))

file = open("students.csv", "w")
file.write("name,age,city,grade\n")
file.write("John Doe,15,Queens,78\n")
file.write("Mike Williams,16,Manhattan,64\n")
file.write("Helen Brown,15,New Paltz,90\n")
file.write("George Smith,16,Saratoga Springs,88\n")
file.write("Peter Gibbs,15,New York,56\n")
file.close()

file = open("students.csv", "r")
header = file.readline()

total = 0
count = 0
best_grade = -1
best_name = ""
best_city = ""

print("Students who failed:")
for line in file:
    line = line.strip()
    parts = line.split(",")
    name = parts[0]
    city = parts[2]
    grade = int(parts[3])

    if grade < 70:
        print(name)

    total = total + grade
    count = count + 1

    if grade > best_grade:
        best_grade = grade
        best_name = name
        best_city = city
file.close()

print("Average grade:", total / count)
print("Best student:", best_name, "from", best_city)

name = input("Name: ")
age = input("Age: ")
city = input("City: ")
grade = input("Grade: ")

file = open("students.csv", "a")
file.write(name + "," + age + "," + city + "," + grade + "\n")
file.close()
print("Student added")

file = open("students.csv", "r")
passed = open("passed.csv", "w")

passed.write(file.readline())
for line in file:
    parts = line.strip().split(",")
    if int(parts[3]) >= 70:
        passed.write(line)

file.close()
passed.close()
print("passed.csv created")

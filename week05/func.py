def square(n):
    return n * n

def cube(n):
    return n * n * n

print("square of 5 is", square(5))
print("cube of 3 is", cube(3))

def letter_grade(grade):
    if grade >= 94:
        return "A"
    elif grade >= 90:
        return "A-"
    elif grade >= 87:
        return "B+"
    elif grade >= 83:
        return "B"
    elif grade >= 80:
        return "B-"
    elif grade >= 77:
        return "C+"
    elif grade >= 73:
        return "C"
    elif grade >= 70:
        return "C-"
    elif grade >= 67:
        return "D+"
    elif grade >= 60:
        return "D"
    else:
        return "F"

print(letter_grade(95))
print(letter_grade(88))
print(letter_grade(68))
print(letter_grade(40))

def count_digits(s):
    count = 0
    for ch in s:
        if ch.isdigit():
            count = count + 1
    return count

print(count_digits("abc3ui6bc8p"))

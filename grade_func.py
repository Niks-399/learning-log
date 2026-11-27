def get_grades(marks):
    if marks >= 80:
        return ("Distinction")
    elif marks >= 35:
        return ("Pass")
    else:
        return ("Fail")

marks = int(input("Please share your marks: "))

print(get_grades(marks))


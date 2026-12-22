# Student: Fahad
# Student ID: 5264-2024
# Lab Task 08 - Task 4: Student Report
# Legacy Code

def show(n, a, b, c):
    print("Name:", n)

    if a >= 50:
        print("Subject 1: Pass")
    else:
        print("Subject 1: Fail")

    if b >= 50:
        print("Subject 2: Pass")
    else:
        print("Subject 2: Fail")

    if c >= 50:
        print("Subject 3: Pass")
    else:
        print("Subject 3: Fail")

    total = a + b + c
    print("Total:", total)
    print("Percentage:", total / 300 * 100)


# Original example from the lab task
show("Fahad", 60, 45, 90)

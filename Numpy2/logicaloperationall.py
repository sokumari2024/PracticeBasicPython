import numpy as np
student1 = np.array(
    [
        ("maths", 40),
        ("science", 50),
        ("english", 60),
        ("history", 70),
        ("geography", 80),
    ],
    dtype=[("subject", "U20"), ("marks", "i4")],
)
passingmask = 50


def checkstudentpass(student, passingmask):
    failedsubjects = student[student["marks"] <= passingmask]
    passingcriteria = np.all(student["marks"] > passingmask)
    if passingcriteria:
        print("student passed the exam")
    else:
        print("student failed in:")
        for result in failedsubjects:
            print(f"{result['subject']}: {result['marks']} marks")

    return failedsubjects


failedsubjects = checkstudentpass(student1, passingmask)

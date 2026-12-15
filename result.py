
def calculate_result(marks):

    if len(marks) != 3:
        raise ValueError("Exactly 3 subjects are required")

    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100")

    total = sum(marks)
    average = total / len(marks)

    if any(mark < 40 for mark in marks):
        status = "Fail"
    else:
        status = "Pass"

    return {
        "total": total,
        "average": average,
        "status": status
    }

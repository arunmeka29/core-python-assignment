# performance_tracker.py

def calculate_average(marks):
    return round(sum(marks) / len(marks), 2)


def analyze_performance(students):
    averages = {}
    top_student = ""
    highest = 0

    for name in students:
        avg = calculate_average(students[name])
        averages[name] = avg

        if avg > highest:
            highest = avg
            top_student = name

    return averages, top_student


students = {
    "John": [85, 78, 92],
    "Alice": [88, 79, 95],
    "Bob": [70, 75, 80]
}

averages, top = analyze_performance(students)

print("Average Marks:", averages)
print("Top Performer:", top)
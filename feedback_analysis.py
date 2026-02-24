# feedback_analysis.py

def calculate_positive_feedback(ratings):
    if not ratings:
        return 0

    positive = 0

    for rating in ratings:
        if rating >= 4:
            positive += 1

    percentage = (positive / len(ratings)) * 100
    return round(percentage, 2)


ratings = [5, 4, 3, 5, 2, 4, 1, 5]

result = calculate_positive_feedback(ratings)

print("Positive Feedback:", str(result) + "%")
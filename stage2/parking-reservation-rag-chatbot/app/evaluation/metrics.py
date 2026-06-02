def calculate_recall(relevant_retrieved, total_relevant):

    return relevant_retrieved / total_relevant


def calculate_precision(relevant_retrieved, total_retrieved):

    return relevant_retrieved / total_retrieved


# Sample Evaluation

recall = calculate_recall(9, 10)

precision = calculate_precision(3, 4)

print(f"Recall@K: {recall}")

print(f"Precision@K: {precision}")
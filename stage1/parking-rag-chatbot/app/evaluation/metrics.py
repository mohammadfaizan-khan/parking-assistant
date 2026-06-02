def calculate_recall_k(relevant_retrieved, total_relevant):

    if total_relevant == 0:
        return 0

    return relevant_retrieved / total_relevant



def calculate_precision_k(relevant_retrieved, total_retrieved):

    if total_retrieved == 0:
        return 0

    return relevant_retrieved / total_retrieved


# Example Usage
recall = calculate_recall_k(9, 10)
precision = calculate_precision_k(9, 12)

print("Recall@K:", round(recall, 2))
print("Precision@K:", round(precision, 2))
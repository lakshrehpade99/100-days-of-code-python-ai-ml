# Day 32: Histogram
import matplotlib.pyplot as plt

test_scores = [55, 62, 67, 70, 72, 75, 78, 80, 82, 85, 88, 90, 92, 95]
plt.hist(test_scores, bins=5, edgecolor="black")
plt.title("Distribution of Test Scores")
plt.xlabel("Score")
plt.ylabel("Number of students")
plt.tight_layout()
plt.show()
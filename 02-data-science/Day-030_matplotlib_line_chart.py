# Day 30: Matplotlib Line Chart
import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5, 6, 7]
study_hours = [1, 2, 1.5, 3, 2.5, 4, 3.5]

plt.plot(days, study_hours, marker="o")
plt.title("Study Hours Over One Week")
plt.xlabel("Day")
plt.ylabel("Hours")
plt.grid(True)
plt.tight_layout()
plt.show()


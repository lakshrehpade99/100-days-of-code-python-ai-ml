# Day 31: Matplotlib Bar Chart
import matplotlib.pyplot as plt

subjects = ["Maths", "Python", "Physics", "English"]
marks = [82, 95, 76, 88]

plt.bar(subjects, marks)
plt.title("Student Marks by Subject")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.tight_layout()
plt.show()
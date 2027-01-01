# Day 33: Pie Chart
import matplotlib.pyplot as plt

labels = ["Python", "Maths", "Projects", "Reading"]
hours = [8, 5, 6, 3]

plt.pie(hours, labels=labels, autopct="%1.1f%%", startangle=90)
plt.title("Weekly Learning Time")
plt.axis("equal")
plt.show()
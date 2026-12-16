# Day 18: Lists and List Operations
scores = [78, 92, 85, 66, 92]
print("Original scores:", scores)

scores.append(88)
scores.remove(66)
scores.sort()

print("Updated scores:", scores)
print("Highest:", max(scores))
print("Average:", sum(scores) / len(scores))
# Day 34: Basic Statistics
import statistics

scores = [65, 72, 72, 80, 85, 90, 96]
print("Mean:", statistics.mean(scores))
print("Median:", statistics.median(scores))
print("Mode:", statistics.mode(scores))
print("Range:", max(scores) - min(scores))
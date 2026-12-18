import datetime
from collections import Counter

# Create log file
with open("server.log", "w") as f:
    for i in range(20):
        f.write(f"{datetime.datetime.now()} INFO Server message {i}\n")

# Read file
with open("server.log", "r") as f:
    data = f.readlines()

levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
words = []

for line in data:
    for x in levels:
        if x in line:
            levels[x] += 1
    words.extend(line.split()[2:])

# Report
with open("report.txt", "w") as f:
    f.write("Lines: " + str(len(data)) + "\n")
    f.write("Words: " + str(sum(len(x.split()) for x in data)) + "\n")
    f.write("Characters: " + str(sum(len(x) for x in data)) + "\n")
    f.write(str(levels) + "\n")
    f.write(str(Counter(words).most_common(5)))

# Audit log
with open("audit.txt", "a") as f:
    f.write(str(datetime.datetime.now()) + "\n")

print("Report and log files created!")

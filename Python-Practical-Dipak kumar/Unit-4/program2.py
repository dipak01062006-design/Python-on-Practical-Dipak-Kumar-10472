import csv
import json
import xml.etree.ElementTree as ET

data = [
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Rahul", "IT", 45, "Pass"],
    [3, "Neha", "ECE", 90, "Pass"],
    [4, "Ravi", "CSE", 70, "Pass"],
    [5, "Priya", "IT", 35, "Fail"],
    [6, "Raj", "ECE", 80, "Pass"],
    [7, "Amit", "CSE", 60, "Pass"],
    [8, "Riya", "IT", 75, "Pass"],
    [9, "Karan", "ECE", 95, "Pass"],
    [10, "Simran", "CSE", 55, "Pass"]
]

fields = ["ID", "Name", "Branch", "Score", "Status"]

# Write CSV
with open("student.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(fields)
    w.writerows(data)

# Read CSV
with open("student.csv") as f:
    records = list(csv.DictReader(f))

scores = [int(x["Score"]) for x in records]
print("Mean:", sum(scores)/len(scores))
print("Min:", min(scores), "Max:", max(scores))

# Filter records
clean = [x for x in records if int(x["Score"]) >= 50]

# JSON
with open("student.json", "w") as f:
    json.dump(clean, f, indent=4)

# XML
root = ET.Element("Students")
for x in clean:
    s = ET.SubElement(root, "Student")
    for k, v in x.items():
        ET.SubElement(s, k).text = v

ET.ElementTree(root).write("student.xml")

# HTML
with open("report.html", "w") as f:
    f.write("<table border='1'><tr>")
    for x in fields:
        f.write("<th>"+x+"</th>")
    f.write("</tr>")

    for row in clean:
        f.write("<tr>")
        for x in fields:
            f.write("<td>"+row[x]+"</td>")
        f.write("</tr>")
    f.write("</table>")

print("All files created successfully!")

html = """ 
<!-- All html is written via the DataReader.py file -->
<html>
    <h1 style="text-align: center;">Everything Ranked</h1>
"""

file_path = "data.txt"

with open(file_path, 'r') as file:
    n = 0

    for line in file:
        n += 1
        line = line.strip()   # removes \n

        html += f"<h2>{n}. {line}</h2><br>"

html += "</html>"

with open("page.html", "w") as file:
    file.write(html)
  




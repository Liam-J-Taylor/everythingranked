html = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Everything Ranked</title>

    <link rel="stylesheet" href="style.css">
</head>

<body>

    <h1>Everything Ranked</h1>

"""

file_path = "data.txt"

with open(file_path, "r") as file:
    n = 0

    for line in file:
        n += 1
        line = line.strip()

        html += f'''
        <div class="list-item">
            <h2>
                <span class="rank-number">{n}.</span>
                {line}
            </h2>
        </div>
        '''

html += """
</body>
</html>
"""

with open("index.html", "w") as file:
    file.write(html)

print("index.html generated successfully.")
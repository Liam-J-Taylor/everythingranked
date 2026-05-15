

html = """
        <html>
            <h1 style = "text-align: center;">Everything Ranked</h1>

            """

file_path = "data.txt"

with open(file_path, 'r') as file:
    file_content = ''
    line = file.readline()
    n = 0
    while line:
        n = n + 1
        file_content += line
        line = file.readline()

        html = html + "<h2>" + str(n) + ". " + str(line) + "</h2><br>"

html = html + "</html>"

                     
with open("page.html", "w") as file:
    file.write(html)
  




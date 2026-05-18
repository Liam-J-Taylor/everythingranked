html = """
<!DOCTYPE html>
<html>

<head>
    <meta charset="UTF-8">
    <title>Everything Ranked</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="style.css">
</head>

<body>

    <h1>Everything Ranked</h1>

    <p class="overview">
        This website exists for me to subjectively (objectively) rank everything.
        Everyday I will update the list with 10 new entries.
        Enjoy!
    </p>

    <div class="search-container">
        <input
            type="text"
            id="searchInput"
            placeholder="Search rankings..."
        >

        <button onclick="searchItem()">
            Search
        </button>
    </div>

    <p id="searchResult"></p>

"""

file_path = "data.txt"

with open(file_path, "r") as file:
    n = 0

    for line in file:
        n += 1
        line = line.strip()

        safe_id = line.lower().replace(" ", "-")

        html += f'''
        <div class="list-item" id="{safe_id}">
            <h2>
                <span class="rank-number">{n}.</span>
                {line}
            </h2>
        </div>
        '''

html += """

<script>

function searchItem() {

    const input = document
        .getElementById("searchInput")
        .value
        .trim()
        .toLowerCase();

    const resultText = document.getElementById("searchResult");

    const items = document.querySelectorAll(".list-item");

    let found = false;

    items.forEach(item => {
        item.classList.remove("highlighted");
    });

    items.forEach(item => {

        const text = item.innerText.toLowerCase();

        if (text.includes(input)) {

            found = true;

            item.classList.add("highlighted");

            item.scrollIntoView({
                behavior: "smooth",
                block: "center"
            });

            resultText.innerText = "";

        }

    });

    if (!found) {

        resultText.innerText = "This item hasn't been added yet.";
    }

}

</script>

</body>
</html>
"""

with open("index.html", "w") as file:
    file.write(html)

print("index.html generated successfully.")
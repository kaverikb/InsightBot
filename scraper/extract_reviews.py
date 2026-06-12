from pathlib import Path
import json

PRODUCT_NAME = "vaseline_gluta_hya"

html = Path(
    "nykaa_page.html"
).read_text(
    encoding="utf-8"
)

start = html.find('"latestReviews":[')

if start == -1:
    print("Reviews not found")
    exit()

start = html.find('[', start)

depth = 0
end = start

for i in range(start, len(html)):

    if html[i] == '[':
        depth += 1

    elif html[i] == ']':
        depth -= 1

        if depth == 0:
            end = i
            break

reviews_json = html[start:end + 1]

reviews = json.loads(reviews_json)

print(f"Found {len(reviews)} reviews")

Path(
    "data/raw_reviews"
).mkdir(
    parents=True,
    exist_ok=True
)

with open(
    f"data/raw_reviews/{PRODUCT_NAME}_reviews.json",
    "w",
    encoding="utf-8"
) as f:
    json.dump(
        reviews,
        f,
        indent=4,
        ensure_ascii=False
    )

print(
    f"Saved to {PRODUCT_NAME}_reviews.json"
)

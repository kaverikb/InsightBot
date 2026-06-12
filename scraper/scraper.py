from playwright.sync_api import sync_playwright

PRODUCT_NAME = "vaseline_gluta_hya"

url = "https://www.nykaa.com/vaseline-gluta-hya-dewy-radiance-lotion-bright/p/26922273?productId=26922273&pps=1&skuId=10415549"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto(
        url,
        wait_until="domcontentloaded"
    )

    page.wait_for_timeout(5000)

    html = page.content()

    with open(
        "nykaa_page.html",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(html)

    print("HTML saved successfully!")

    browser.close()
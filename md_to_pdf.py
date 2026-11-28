import asyncio
import sys
import os
from playwright.async_api import async_playwright
from config import OUTPUT_HTML, OUTPUT_PDF

async def convert():
    if not os.path.exists(OUTPUT_HTML):
        print(f"خطا: فایل {OUTPUT_HTML} پیدا نشد. اول md_to_html.py را اجرا کنید.")
        sys.exit(1)

    print("در حال تبدیل HTML به PDF با مرورگر...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        file_url = f"file:///{os.path.abspath(OUTPUT_HTML)}"
        await page.goto(file_url, wait_until="networkidle")
        await page.wait_for_timeout(3000)
        
        await page.pdf(
            path=OUTPUT_PDF,
            format="A4",
            margin={"top": "1.5cm", "bottom": "1.5cm", "left": "1.5cm", "right": "1.5cm"},
            print_background=True,
            prefer_css_page_size=True
        )
        await browser.close()
    print(f"✔ PDF ساخته شد: {OUTPUT_PDF}")

if __name__ == "__main__":
    asyncio.run(convert())

from playwright.sync_api import sync_playwright
import os

url = "http://localhost:8081/informe_ejecutivo.html"
output = os.path.join(os.path.dirname(__file__), "Informe_Ejecutivo_Mecenazgo_2026.pdf")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(url, wait_until="networkidle")
    # Wait for fonts to load
    page.wait_for_timeout(2000)
    page.pdf(
        path=output,
        format="A4",
        margin={"top": "8mm", "bottom": "8mm", "left": "8mm", "right": "8mm"},
        print_background=True,
    )
    browser.close()

print(f"PDF generado: {output}")
print(f"Tamaño: {os.path.getsize(output):,} bytes")

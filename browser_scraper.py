# from playwright.sync_api import sync_playwright
# import re
# import json

# url = "https://divar.ir/v/gaYEgPiw"

# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False, channel="chrome")
#     page = browser.new_page()

#     page.goto(url)
#     page.wait_for_timeout(5000)

#     html = page.content()

#     scripts = page.query_selector_all("script")

#     for s in scripts:
#         txt = s.inner_text()
#         if "__PRELOADED_STATE__" in txt:
#             print("FOUND SCRIPT")
#             print(txt[:2000])
#             break

#         for s in scripts:
#             txt = s.inner_text()

#             if "__PRELOADED_STATE__" in txt:

#                 print("FOUND SCRIPT")

#                 print("post" in txt)
#                 print("widget" in txt)
#                 print("detail" in txt)
#                 print("business_data" in txt)
#                 print("sections" in txt)
#                 print("grouped" in txt)

#                 break

#     browser.close()

from playwright.sync_api import sync_playwright

url = "https://divar.ir/v/gaYEgPiw"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, channel="chrome")
    page = browser.new_page()

    page.on("response", lambda r: print(r.url))

    page.goto(url)
    page.wait_for_timeout(8000)

    browser.close()
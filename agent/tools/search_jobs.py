from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import requests



linkedinLink = "https://www.linkedin.com/jobs/search/?"

def search_jobs(request):

    match request['website'].lower():

        case "linkedin":
            return search_linkedin2(
                request['jobTitle'],
                request['searchCount']
            )

        case "indeed":
            return search_indeed(
                request['jobTitle'],
                request['searchCount']
            )

        case _:
            raise Exception("Unsupported website")
        







def search_linkedin(jobTitle, searchCount):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        url = (
        "https://www.linkedin.com/jobs/search/" f"?keywords={jobTitle}")
        
        page.goto(url)

        #debugging for timeout
        print(page.url)
        print(page.title())

        dismiss = page.get_by_role("button", name="Dismiss").first

        if dismiss.is_visible():
            dismiss.click()

        with open("debug.html", "w", encoding="utf8") as f:
            f.write(page.content())


        cards = page.locator(".base-search-card")
        results = []
        for i in range(min(searchCount, cards.count())):

            card = cards.nth(i)
            #card.click(force=True)
            #page.wait_for_timeout(1000)

            card.locator(".base-card__full-link").click(force=True)
            page.wait_for_load_state("networkidle")

            ###More Debugging
            active = page.locator(".job-search-card--active")
            print(active.locator(".base-search-card__title").inner_text())
            print(page.locator(".top-card-layout__title").inner_text())
            ###


            card.locator(".base-search-card__title").wait_for()

            title = card.locator(
                ".base-search-card__title"
            ).first.inner_text()

            company = card.locator(
                ".base-search-card__subtitle"
            ).inner_text()

                
            link = card.locator(".base-card__full-link").get_attribute("href")
            print("\n Link for job found " + link)

            expected = title
            page.wait_for_function(
                """
                expected => {
                    const el = document.querySelector('.top-card-layout__title');
                    return el && el.innerText.trim() === expected;
                }
                """, arg=expected)

            info = page.locator(".show-more-less-html__markup")
            description = info.inner_text()
            #debug
            print(info.count())

            results.append({
                "title": title,
                "company": company,
                #"location": location,
                "link": link,
                "Description": description
            })
        browser.close()
        return results
    















def search_linkedin2(jobTitle, searchCount):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)   # Easier to debug visually
        page = browser.new_page()

        url = (
            "https://www.linkedin.com/jobs/search/"
            f"?keywords={jobTitle}"
        )

        page.goto(url)

        print(page.url)
        print(page.title())

        dismiss = page.get_by_role("button", name="Dismiss").first
        if dismiss.is_visible():
            dismiss.click()

        cards = page.locator(".base-search-card")
        results = []

        for i in range(min(searchCount, cards.count())):

            print(f"\n========== Job {i + 1} ==========\n")

            card = cards.nth(i)

            # Grab the expected title BEFORE clicking
            expected_title = card.locator(
                ".base-search-card__title"
            ).inner_text().strip()

            print("Expected title:", expected_title)

            # Click the posting
            card.locator(".base-card__full-link").click(force=True)

            #
            # Debugging:
            # Watch the detail panel title for 5 seconds.
            #
            matched = False
            for j in range(10):
                detail_title = page.locator(
                    ".top-card-layout__title"
                ).inner_text().strip()

                print(f"{j}: {detail_title}")

                if detail_title == expected_title:
                    print("Detail panel matches expected title.")
                    matched = True
                    break

                page.wait_for_timeout(900)

            if not matched:
                print("Warning: Detail panel never matched expected title.")
            
            '''
            matched = False

            for _ in range(10):

                detail_title = page.locator(
                    ".top-card-layout__title"
                ).inner_text().strip()

                if detail_title == expected_title:
                    matched = True
                    break

                page.wait_for_timeout(500)

            if not matched:
                print("Warning: Detail panel never matched expected title.")
            '''





            #
            # Current active card
            #
            active = page.locator(".job-search-card--active")
            print(
                "Active card:",
                active.locator(".base-search-card__title").inner_text()
            )

            #
            # Read card information
            #
            title = expected_title

            company = card.locator(
                ".base-search-card__subtitle"
            ).inner_text()

            link = card.locator(
                ".base-card__full-link"
            ).get_attribute("href")

            print("Link:", link)

            #
            # Description
            #
            description_locator = page.locator(
                ".show-more-less-html__markup"
            )

            print(
                "Description count:",
                description_locator.count()
            )

            description = description_locator.inner_text()

            print("Description preview:")
            print(description[:200])

            results.append({
                "title": title,
                "company": company,
                "link": link,
                "Description": description
            })

        browser.close()
        return results


def search_indeed(jobTitle, searchCount):
    return "fuck"



'''
show-more-less-html__markup relative overflow-hidden





show-more-less-html__markup show-more-less-html__markup--clamp-after-5
            relative overflow-hidden
'''
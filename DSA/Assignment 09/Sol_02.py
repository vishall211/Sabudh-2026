from selenium import webdriver
from bs4 import BeautifulSoup

# Complete CAPTCHA manually in Chrome and follow the terminal instructions.

url = "https://www.imdb.com/title/tt23790740/"

driver = webdriver.Chrome()

driver.get(url)
input("\nComplete CAPTCHA if shown, then press Enter: ")

soup = BeautifulSoup(driver.page_source, "html.parser")

# Extract the storyline
storyline = soup.select_one('[data-testid="plot-xl"]')

if storyline:
    print("Storyline:", storyline.get_text(strip=True))
else:
    print("\nStoryline not found")

driver.get(url + "reviews/")
input("\nWait until the reviews are visible, then press Enter: ")

soup = BeautifulSoup(driver.page_source, "html.parser")

# Extract reviews
reviews = soup.select('[data-testid="review-content"]')

if not reviews:
    reviews = soup.select(".ipc-html-content-inner-div")

# Print the first 3 reviews
print("\nFirst 3 Reviews:")

for i, review in enumerate(reviews[:3], 1):
    print(f"\nReview {i}:")
    print(review.get_text(strip=True))

if not reviews:
    print("No reviews found")
    print("Page title:", driver.title)
    print("Current URL:", driver.current_url)

driver.quit()
print("\n")
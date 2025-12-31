# pacho.py

import sqlite3
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def fetch_quotes():
    options = Options()
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)

    url = "http://quotes.toscrape.com/js/"
    driver.get(url)
    all_data = []

    for page in range(5):
        time.sleep(1)
        quotes = driver.find_elements(By.CLASS_NAME, "quote")

        for q in quotes:
            text = q.find_element(By.CLASS_NAME, "text").text
            author = q.find_element(By.CLASS_NAME, "author").text
            tags_elems = q.find_elements(By.CSS_SELECTOR, ".tags .tag")
            tags = ",".join([tag.text for tag in tags_elems])
            all_data.append((text, author, tags))

        next_btn = driver.find_element(By.CSS_SELECTOR, ".next > a")
        next_btn.click()

    driver.quit()
    return all_data

def save_to_db(quotes):
    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            author TEXT NOT NULL,
            tags TEXT,
            UNIQUE(text, author)
        )
    """)
    inserted_count = 0
    updated_count = 0

    for text, author, tags in quotes:
        cur.execute("SELECT tags FROM quotes WHERE text=? AND author=?", (text, author))
        row = cur.fetchone()
        if row is None:
            cur.execute("INSERT INTO quotes (text,author,tags) VALUES (?,?,?)", (text, author, tags))
            inserted_count += 1
        else:
            existing_tags = row[0] or ""
            if existing_tags != tags:
                cur.execute("UPDATE quotes SET tags=? WHERE text=? AND author=?", (tags, text, author))
                updated_count += cur.rowcount if cur.rowcount > 0 else 1

    conn.commit()
    conn.close()
    return inserted_count, updated_count

if __name__ == "__main__":
    data = fetch_quotes()
    inserted, updated = save_to_db(data)
    print(f"完成爬蟲並新增資料 {inserted} 筆，更新 {updated} 筆")

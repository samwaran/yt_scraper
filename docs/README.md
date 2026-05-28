# 🎥 YouTube Comment Scraper

A fast and lightweight YouTube comment scraper built with Playwright.
Scrape comments, usernames, likes, timestamps, and export them directly into CSV or JSON — no API key required.

---

## ✨ Features

* ⚡ Fast browser automation using Playwright
* 💬 Scrapes YouTube comments dynamically
* 👤 Extract usernames
* ❤️ Extract likes
* 🕒 Extract timestamps
* ♾️ Infinite scroll support
* 📁 Export to CSV
* 🧾 Export to JSON
* 🔓 No YouTube API required
* 🖥️ Headless or visible browser mode

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/youtube-comment-scraper.git

cd youtube-comment-scraper
```

---

### 2. Install dependencies

```bash
pip install playwright pandas
```

---

### 3. Install Playwright browsers

```bash
python -m playwright install
```

---

## 🚀 Usage

Open the scraper file and update:



---

## 📂 Output

The scraper exports:

### CSV

```bash
youtube_comments.csv
```

### JSON

```bash
youtube_comments.json
```

---

## 🧾 Example JSON Output

```json
[
    {
        "username": "John",
        "comment": "Amazing video 🔥",
        "likes": "102",
        "time": "2 days ago"
    }
]
```

---

## 🛠 Tech Stack

* Python
* Playwright
* Pandas

---

## ⚠️ Notes

* YouTube structure changes may occasionally require selector updates.
* Large scraping sessions may trigger rate limits.
* Use responsibly and respect platform policies.

---

## 🔮 Planned Features

* Reply scraping
* Channel-wide scraping
* Shorts comment scraping
* GUI application
* Sentiment analysis
* AI comment categorization
* Proxy rotation
* Async ultra-fast scraping

---

## 🤝 Contributing

Pull requests are welcome.
For major changes, open an issue first to discuss what you’d like to change.

---

## 📜 License

MIT License

---

## ☕ Built For Curious People

Designed for:

* researchers
* analysts
* builders
* digital anthropologists
* chaos enjoyers

Scrape responsibly.
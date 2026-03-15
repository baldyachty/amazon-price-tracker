<h1 align="center">Amazon Price Tracker Bot 🛒📉</h1>

<div align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Requests-2CA5E0?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/BeautifulSoup-gray?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Dotenv-E34F26?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Automation-Black?style=for-the-badge"/>
</div>

---

## 📌 Overview
The Amazon Price Tracker Bot is a Python automation script engineered to monitor e-commerce product pages for price fluctuations. It combines web scraping and HTML parsing to extract live pricing data, automatically triggering secure email notifications when a product drops below the user's target price threshold.

---

## ⚙️ Core Features
* **Live Web Scraping:** Uses the `requests` library with customized HTTP headers to bypass basic automated bot detection and fetch live HTML data.
* **HTML Parsing:** Implements `BeautifulSoup` to accurately extract and clean specific price elements from Amazon's complex DOM structure.
* **Automated Email Alerts:** Integrates `smtplib` to establish a secure TLS connection, sending real-time email notifications with direct purchase links when a price drop is detected.
* **Secure Credential Management:** Leverages `python-dotenv` to keep sensitive email credentials securely stored outside of the source code.

---

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/baldyachty/amazon-price-tracker.git](https://github.com/baldyachty/amazon-price-tracker.git)
cd amazon-price-tracker
```

### 2. Set Up Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory:
```env
MY_EMAIL=your_email@gmail.com
MY_APP_PASSWORD=your_gmail_app_password
```

### 4. Run the Bot
```bash
python main.py
```

---

## 🎮 Usage Guide (Quick Reference)

| Step | Action | Expected Output |
| :--- | :--- | :--- |
| **1** | Run `python main.py` | Initializes the bot in the terminal. |
| **2** | Paste Amazon URL | Prompts: `Paste the Amazon product link here:` |
| **3** | Enter Target Price | Prompts: `What is your target price? (e.g. 150000) KES:` |
| **4** | Standby | Scrapes the page. If the price drops, an email is sent. |

---

**Maintained by [baldyachty](https://github.com/baldyachty)**

StockPulse 📈

StockPulse is a Python-based automated stock monitoring system that tracks real-time stock price movements and sends SMS alerts when the price fluctuates beyond a defined percentage threshold. Along with price alerts, it also fetches the top 3 latest news headlines related to the company and provides brief summaries for better market context.

## Features
- Real-time stock price tracking
- Percentage-based volatility detection
- SMS notifications for significant price changes
- Fetches top 3 related news headlines
- Brief summary of each news article
- Secure handling of API keys using `.env` files

## Tech Stack
- Python
- Requests (API calls)
- Twilio API(SMS notifications)
- News API (Headlines & summaries)
- python-dotenv (Environment variable management)


## Project Structure
stockpulse/
│
├── main.py
├── .gitignore
├── .env.example
└── README.md

---

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/stockpulse.git
cd stockpulse
2. Install Dependencies
pip install -r requirements.txt

(or manually install: requests, python-dotenv, twilio)

3. Create a .env File:
Create a .env file in the root directory and add:
NEWS_API_KEY=your_news_api_key
ACCOUNT_SID=your_twilio_sid
AUTH_TOKEN=your_twilio_auth_token
RECEIVERS_PHONE_NO=your_phone_number

#Do not commit .env to GitHub.

4. Run the Application
python main.py
How It Works:
•	Fetches live stock price using a financial API.
•	Compares current price with previous value.
•	If fluctuation exceeds the threshold (e.g., 1%), triggers an alert.
•	Retrieves top 3 related news articles.

  Sends SMS containing:
•	Price change alert
•	Headlines
•	Short summaries

Configuration:
You can modify these in main.py:
STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
THRESHOLD = 0.01

Security Notes:
API keys are stored using environment variables.
.env file is ignored via .gitignore.
.env.example is provided as a template.

Future Improvements:
•	Multi-stock tracking
•	Email notifications
•	Web dashboard
•	Historical analytics
•	Sentiment analysis on news articles

Author
Samit Kashyap

License
This project is for educational and personal portfolio use.


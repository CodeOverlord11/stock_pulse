import requests
from dotenv import load_dotenv
import os
from twilio.rest import Client
STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

    
load_dotenv()
news_api_key=os.getenv("news_api_key")
account_sid=os.getenv("account_sid")
auth_token=os.getenv("auth_token")
receivers_phone_no=os.gentenv("receivers_phone_no")

def get_news(rise_or_fall):
    params={
        'q':COMPANY_NAME,
        'apiKey':news_api_key,
        'from':prev_date,
        'to':current_date,
        'language':'en', 
        'searchIn':'title,content',    
    }
    news_data=requests.get(url='https://newsapi.org/v2/everything?',params=params)
    news_data=news_data.json()['articles']
    three_articles=news_data[:3]
    print(three_articles)
    sms_body=f'{STOCK}: {rise_or_fall}{round(percentage_change,2)}'+"%"
    for _ in range(3):

        sms_body+="\n"+"Headline : "+three_articles[_]['title']+"\n"+"Description : "+three_articles[_]['description']+"\n"+"Reader Here : "+three_articles[_]['url']+"\n"
    return sms_body

def send_sms(rise_or_fall):

    account_sid=account_sid
    auth_token=auth_token
    from_phone_no='+12298505433'
    to_phone_no=receivers_phone_no
    client = Client(account_sid, auth_token)


    message = client.messages.create(
        body=get_news(rise_or_fall),
        from_=from_phone_no,
        to=to_phone_no,
    )

stock_api_key='VG4UVJ8OFZIVBUPU'
parameters={
        'function':'TIME_SERIES_DAILY',
        'symbol':STOCK,
        'apikey':stock_api_key,
    }
stock_data=requests.get(url='https://www.alphavantage.co/query?',params=parameters)
stock_data.raise_for_status()
stock_data=stock_data.json()



current_closing_price=stock_data['Time Series (Daily)'][list(stock_data['Time Series (Daily)'].keys())[0]]['4. close']
current_date=list(stock_data['Time Series (Daily)'].keys())[0]
prev_closing_price=stock_data['Time Series (Daily)'][list(stock_data['Time Series (Daily)'].keys())[1]]['4. close']
prev_date=list(stock_data['Time Series (Daily)'].keys())[1]
percentage_change=((float(current_closing_price)-float(prev_closing_price))/float(current_closing_price))*100
if percentage_change>=1:
    send_sms("🔺")

elif  percentage_change<=-1:
    send_sms("🔻")
    

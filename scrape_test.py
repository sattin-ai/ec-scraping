import requests
from bs4 import BeautifulSoup
import time
import gspread
from google.oauth2.service_account import Credentials

# --- 設定エリア ---
JSON_FILE = 'credentials.json'  # フォルダに置いたJSONファイル名
SHEET_NAME = 'EC商品管理'        # ★あなたが作成したスプレッドシートの名前に変更してください
URL = "http://books.toscrape.com/"

# 1. スプレッドシートに接続する関数
def connect_sheet():
    # 認証用のスコープ（権限の範囲）を設定
    scopes = [
        'https://www.googleapis.com/auth/spreadsheets',
        'https://www.googleapis.com/auth/drive'
    ]
    # JSONファイルを使って認証
    creds = Credentials.from_service_account_file(JSON_FILE, scopes=scopes)
    client = gspread.authorize(creds)
    # 指定した名前のスプレッドシートを開く
    return client.open(SHEET_NAME).sheet1

# 2. メインの処理
def scrape_and_save():
    print("スプレッドシートに接続中...")
    sheet = connect_sheet()
    
    # シートをきれいにして、見出しを書く
    sheet.clear()
    sheet.append_row(["商品名", "価格"])
    
    print("スクレイピングを開始します...")
    response = requests.get(URL)
    response.encoding = response.apparent_encoding
    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        
        # スプレッドシートに1行追加
        sheet.append_row([title, price])
        print(f"保存完了: {title}")
        
        # 1秒待機（サーバーへの負荷軽減）
        time.sleep(1)

    print("すべてのデータの保存が終わりました！")

if __name__ == "__main__":
    scrape_and_save()
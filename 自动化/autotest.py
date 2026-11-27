import requests
from bs4 import BeautifulSoup

# 1. 发送请求，伪装浏览器请求头
url = "https://books.toscrape.com/"  # 专门用于爬虫测试的公益网站
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
response = requests.get(url, headers=headers)
response.encoding = "utf-8"

# 2. 解析页面，提取所有书名和价格
soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_="product_pod")

for book in books:
    title = book.h3.a.get("title")  # 提取书名属性
    price = book.find("p", class_="price_color").get_text()  # 提取价格
    start = book.p.get("class")   # 提取星级
    print(f"书名：{title}\n价格：{price}\n星级：{start[1]}\n")

#发送 post 请求到 https://httpbin.org/post，携带表单数据 {"name": "test", "age": 20}，打印返回的 JSON 结果
url1 = "https://httpbin.org/post"
data = {"name": "test", "age": 20}
response1 = requests.post(url1, data=data)
response1.encoding = "utf-8"
print(f"{response1.json()}")
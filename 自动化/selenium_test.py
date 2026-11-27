from os import name
from tkinter import EXCEPTION
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# 配置无头模式
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")

# 启动浏览器
driver = webdriver.Chrome(options=options)
driver.implicitly_wait(10)  # 全局隐式等待10秒

try:
    # 打开网页
    driver.get("https://books.toscrape.com/catalogue/category/books/travel_2/index.html")
    # 定位筛选项，点击(涉及页面跳转，直接在结果页面定位，无需经过点击操作)
    #driver.find_element(By.CSS_SELECTOR, "#default > div > div > div > aside > div.side_categories > ul > li > ul > li:nth-child(1) > a").click
    
    # 显式等待结果加载，获取第一条结果标题
    first_result = WebDriverWait[WebDriver](driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div/div/div/div/div[1]/h1"))
    )
    print("页面标题：", first_result.text)

    # 1. 批量定位所有商品容器（每个商品对应一个该元素）
    # 用显式等待确保商品加载完成，避免返回空列表

    books = WebDriverWait[WebDriver](driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "article.product_pod"))
    )


    # 2. 遍历每个商品容器，提取名称
    books_name = []
    for book in books:
        name_elem = book.find_element(By.CSS_SELECTOR,"h3 a")
        book_name = name_elem.get_attribute("title") # 提取书名属性
        books_name.append(book_name)
        
    #3.输出结果
    print(f"共获得{len(books_name)}本书：")
    for idx,name in enumerate(books_name,1):
        print(f"{idx}:{name}")

except Exception as e:
    print("运行出错：",e)

finally:
    driver.quit()  # 确保浏览器正常关闭
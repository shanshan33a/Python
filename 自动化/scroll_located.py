from os import name
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.webdriver import WebDriver


# 配置无头模式
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")

# 启动浏览器
driver = webdriver.Chrome(options=options)
driver.implicitly_wait(10)  # 全局隐式等待10秒



def scroll_load_all_products(driver , max_scroll = 5):
    """滚动加载所有商品，max_scroll 为最大滚动次数"""
    all_products = []
    last_count = 0

    for _ in range(max_scroll):
        #滚动到页面底部
        driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
        time.sleep(2)#等待接口返回和渲染

        #重新获取所有商品
        current_items = driver.find_elements(By.CSS_SELECTOR ,"article.product_pod")
        current_count = len(current_items)

        #商品数量不再增加，说明加载完毕
        if current_count == last_count :
            break
        last_count = current_count

    #最后统一提取所有商品的名字
    for item in current_items :
        name = item.find_element(By.CSS_SELECTOR , "h3 a").get_attribute("title")
        all_products.append(name)


    return all_products

try:
    # 打开网页
    driver.get("https://books.toscrape.com/catalogue/category/books/travel_2/index.html")

    # 显式等待结果加载，获取第一条结果标题
    first_result = WebDriverWait[WebDriver](driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "/html/body/div/div/div/div/div[1]/h1"))
        )
    print("页面标题：", first_result.text)
    
    all_products = scroll_load_all_products(driver)

    print(f"共输出{len(all_products)}本书：")
    for idx,name in enumerate(all_products,1):
        print(f"{idx}:{name}")


except Exception as e:
    print("运行出错：",e)

finally:
    driver.quit()  # 确保浏览器正常关闭


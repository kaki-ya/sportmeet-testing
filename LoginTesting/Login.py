from selenium import webdriver
from time import sleep
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


service = Service(executable_path=r"D:\测试\chromedriver\chromedriver.exe")

driver = webdriver.Chrome(service=service)

# 最大化浏览器
driver.maximize_window()

print("启动成功！！！")

# 驱动获取登录界面
driver.get('http://172.20.10.6:8080/#/Login')

print("获取到登录页面！！")

# 休息2秒
sleep(2)

# 填写数据
driver.find_element(By.ID, "username").send_keys('吃不下了猪')
driver.find_element(By.ID, "password").send_keys('123456')
driver.find_element(By.XPATH, '//option[@value="admin"]').click()

print("填写完登陆数据！！")

# 获取按钮并点击
login_button = driver.find_element(By.XPATH, '//button[text()="登录"]')
login_button.click()

print("登陆成功！！")

# 休息一秒
sleep(1)

# 进入主页面 等待4秒展示轮转图片
sleep(1)

# 点击上方导航栏切换页面
athlete_nav = driver.find_element(By.ID , 'Athlete')
athlete_nav.click()

print("切换运动员页面成功！！")

sleep(4)

# 点击第3个card test
cards = driver.find_elements(By.ID, 'AthleteIndividual')
cards[2].click()

print("点击第3名用户 进入详细信息页面成功！！")

sleep(1)

# 点击修改运动员
driver.find_element(By.ID, "changeAthlete").click()

sleep(1)

# 修应姓名
name_input = driver.find_element(By.ID, "changeName")
name_input.clear()
name_input.send_keys("test1")

sleep(0.5)

# 点击保存修改
driver.find_element(By.ID, "saveChange").click()

print("修改成功！！！")

sleep(0.5)

# 点击报名项目
driver.find_element(By.ID , 'addEvent').click()


input("按Enter键关闭浏览器，不按则保持打开：")
driver.quit()
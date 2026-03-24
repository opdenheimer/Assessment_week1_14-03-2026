from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()
site1=driver.get("https://www.thesouledstore.com")
print("Website:", site1)
print("Title:", driver.title)
sleep(2)
site2=driver.get("https://www.nike.com")
print("Website:", site2)
print("Title:", driver.title)
sleep(2)
site2=driver.get("https://www.amazon.com")
print("Website:", site2)
print("Title:", driver.title)
sleep(2)
site3=driver.get("https://www.bbc.com")
print("Website:", site3)
print("Title:", driver.title)
sleep(2)# News website
site4=driver.get("https://www.python.org")
print("Website:", site4)
print("Title:", driver.title)
sleep(2)
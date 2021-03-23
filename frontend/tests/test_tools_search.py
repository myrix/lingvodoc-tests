#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
sys.path.append('./config')
import config
from config import *


#logout
def test_open_tools_search():
    logout()
    click_menu('Tools')
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Search']/../a"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//h3[text() = 'Search']")))

def test_search_01():
    #search for: Категориальое ударение
    search_string = u'Категориальое ударение'
    maps_search(search_string)
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Found ')]")))
    assert_equal('Found 1 results on map', element.text)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[contains(text(),'Only registered users can create new search links')]"))) #393

def test_view_lexical_entry():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Uralic']")))
    #expand
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[@aria-label='Expand'][1]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Udmurt']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[@aria-label='Expand'][1]"))).click()
    dict_name = 'Dictionary of the Middle Subdialect of the Udmurt Language (Village Vylyngurt, Syumsinsky District)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = '" + dict_name + "']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[@aria-label='Expand'][1]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[contains(text(),'" + Lexical_entries + "')]"))).click()
    #TBD: add table verification
    time.sleep(2) #do not remove
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[text() = '" + Cancel + "']"))).click()

def test_map_point():
    #zoom out and click on the mark on the map
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//a[@class='leaflet-control-zoom-out']"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'leaflet-marker-icon')]/span"))).click()
    time.sleep(1) #do not remove
    #TBD: add more verification points

def test_open_pdf():
    pdf_name = u'Информация о д. Вылынгурт.pdf'
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active') and contains(@class,'small')]//button[contains(text(),'" + pdf_name + "')]")))
    element.click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='header' and contains(text(),'" + pdf_name + "')]")))
    # close window
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = '" + pdf_name + "']/../i"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = '" + pdf_name + "']/../../../../i"))).click()
    #TBD: verify pdf text (iframe)

def test_tools_search_export_to_xlsx_01():
    #  https://github.com/ispras/lingvodoc-react/issues/224
    login(admin, password)
    open_initial_page()
    click_menu('Tools')
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Search']/../a"))).click()
    elt = WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Search String']")))
    elt.clear()
    elt.send_keys(u"кожа")
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//label[text() =  'Export to XLSX']"))).click()
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=10)

def test_export_to_xlsx_02():
    #  https://github.com/ispras/lingvodoc-react/issues/224
    open_initial_page()
    click_menu('Tools')
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Search']/../a"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Select languages']"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Uncheck all']"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'search-language-tree__items']/div[1]//button[@class='search-language-tree__button search-language-tree__button_collapse']"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Khanty']/../div[1]"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Close']"))).click()
    elt = WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Search String']")))
    elt.clear()
    elt.send_keys(u"кожа")
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//label[text() =  'Export to XLSX']"))).click()
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=10)

def test_get_link_to_search_results():
    #393
    open_initial_page()
    click_menu('Tools')
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Search']/../a"))).click()
    elt = WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Search String']")))
    elt.clear()
    elt.send_keys(u"something_that_cannot_be_found")
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() =  'Search']"))).click()
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Found ')]")))
    assert_equal('Found 0 results on map', element.text)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[contains(text(),'Get link to search results')]"))).click()
    #verify that link is created
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Link to search results:')]")))
    link_text = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Link to search results:')]/a"))).text
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Link to search results:')]/a"))).click()
    time.sleep(1) #do not remove
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Found ')]")))
    assert_equal('Found 0 results on map', element.text)
    #verify that url is changed after clicking on the link
    new_url = config.driver.current_url
    assert_equal(link_text, new_url)   

#TBD:
#add more verification points
#click point on the map - no files
#Search1, Search2 (colors + Both results on the same map)

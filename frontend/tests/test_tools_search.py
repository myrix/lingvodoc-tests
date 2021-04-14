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
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Search']/../a").click()
    waitForXpath("//h3[text() = 'Search']", 15)

def test_search_01():
    #search for: Категориальое ударение
    search_string = u'Категориальое ударение'
    maps_search(search_string)
    element = waitForXpath("//div[contains(text(),'Found ')]", 15)
    assert_equal('Found 1 results on map', element.text)
    waitForXpath("//button[contains(text(),'Only registered users can create new search links')]") #393

def test_view_lexical_entry():
    waitForXpath("//span[text() = 'Uralic']")
    #expand
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    waitForXpath("//span[text() = 'Udmurt']")
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    dict_name = 'Dictionary of the Middle Subdialect of the Udmurt Language (Village Vylyngurt, Syumsinsky District)'
    waitForXpath("//span[text() = '" + dict_name + "']")
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    waitForXpath("//a[contains(text(),'" + Lexical_entries + "')]").click()
    #TBD: add table verification
    time.sleep(2) #do not remove
    waitForXpath("//div/button[text() = '" + Cancel + "']").click()

def test_map_point():
    #zoom out and click on the mark on the map
    waitForXpath("//a[@class='leaflet-control-zoom-out']", 10).click()
    time.sleep(1) #do not remove
    waitForXpath("//div[contains(@class,'leaflet-marker-icon')]/span", 10).click()
    time.sleep(1) #do not remove
    #TBD: add more verification points

def test_open_pdf():
    pdf_name = u'Информация о д. Вылынгурт.pdf'
    element = waitForXpath("//div[contains(@class,'visible active') and contains(@class,'small')]//button[contains(text(),'" + pdf_name + "')]", 15)
    element.click()
    waitForXpath("//div[@class='header' and contains(text(),'" + pdf_name + "')]")
    # close window
    waitForXpath("//div[text() = '" + pdf_name + "']/../i", 10).click()
    waitForXpath("//button[text() = '" + pdf_name + "']/../../../../i", 10).click()
    #TBD: verify pdf text (iframe)

def test_tools_search_export_to_xlsx_01():
    #  https://github.com/ispras/lingvodoc-react/issues/224
    login(admin, password)
    open_initial_page()
    click_menu('Tools')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Search']/../a", 3).click()
    elt = waitForXpath("//input[@placeholder='Search String']", 20)
    elt.clear()
    elt.send_keys(u"кожа")
    waitForXpath("//label[text() =  'Export to XLSX']", 10).click()
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=10)

def test_export_to_xlsx_02():
    #  https://github.com/ispras/lingvodoc-react/issues/224
    open_initial_page()
    click_menu('Tools')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Search']/../a", 3).click()
    waitForXpath("//button[text() = 'Select languages']", 15).click()
    waitForXpath("//button[text() = 'Uncheck all']", 10).click()
    waitForXpath("//div[@class = 'search-language-tree__items']/div[1]//button[@class='search-language-tree__button search-language-tree__button_collapse']", 10).click()
    waitForXpath("//div[text() = 'Khanty']/../div[1]", 10).click()
    waitForXpath("//button[text() = 'Close']", 10).click()
    elt = waitForXpath("//input[@placeholder='Search String']", 20)
    elt.clear()
    elt.send_keys(u"кожа")
    waitForXpath("//label[text() =  'Export to XLSX']", 10).click()
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=10)

def test_get_link_to_search_results():
    #393
    open_initial_page()
    click_menu('Tools')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Search']/../a", 3).click()
    elt = waitForXpath("//input[@placeholder='Search String']", 20)
    elt.clear()
    elt.send_keys(u"something_that_cannot_be_found")
    waitForXpath("//button[text() =  'Search']", 10).click()
    element = waitForXpath("//div[contains(text(),'Found ')]", 15)
    assert_equal('Found 0 results on map', element.text)
    waitForXpath("//button[contains(text(),'Get link to search results')]", 15).click()
    #verify that link is created
    time.sleep(1) #do not remove
    waitForXpath("//div[contains(text(),'Link to search results:')]", 15)
    link_text = waitForXpath("//div[contains(text(),'Link to search results:')]/a").text
    waitForXpath("//div[contains(text(),'Link to search results:')]/a", 15).click()
    time.sleep(1) #do not remove
    element = waitForXpath("//div[contains(text(),'Found ')]", 15)
    assert_equal('Found 0 results on map', element.text)
    #verify that url is changed after clicking on the link
    new_url = config.driver.current_url
    assert_equal(link_text, new_url)   

#TBD:
#add more verification points
#click point on the map - no files
#Search1, Search2 (colors + Both results on the same map)

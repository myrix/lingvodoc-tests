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
import requests

#logout
def test_open_tools_search():
    logout()
    submenu('Tools', 'Search and map’s creating')
    waitForXpath("//h3[text() = 'Search']", 15)

def test_search_01():
    #search for: Категориальое ударение
    search_string = 'Категориальое ударение'
    maps_search(search_string)
    element = waitForXpath("//div[starts-with(text(), 'Found')]", 3)  #391
    assert_equal('Found 1 results, 1 on map', element.text)
    waitForXpath("//button[contains(text(),'Only registered users can create new search links')]") #393

def test_view_lexical_entry():
    #Uralic-Udmurt-Middle
    waitForXpath("//span[text() = 'Uralic']")
    #expand
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    waitForXpath("//span[text() = 'Permian']")
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    waitForXpath("//span[text() = 'Udmurt']")
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    waitForXpath("//span[text() = 'Middle']")
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    dict_name = 'Dictionary of the Middle Subdialect of the Udmurt Language (Village Vylyngurt, Syumsinsky District)'
    waitForXpath("//span[text() = '" + dict_name + "']")
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    waitForXpath("//a[contains(text(),'" + Lexical_entries + "')]").click()
    #TBD: add table verification
    time.sleep(2) #do not remove
    click_button_in_dialog('Cancel')

def test_map_point():
    #zoom out and click on the mark on the map
    waitForXpath("//a[@class='leaflet-control-zoom-out']", 10).click()
    time.sleep(1) #do not remove
    waitForXpath("//div[contains(@class,'leaflet-marker-icon')]/span", 10).click()
    time.sleep(1) #do not remove
    #TBD: add more verification points

def test_open_pdf():
    pdf_name = 'Информация о д. Вылынгурт.pdf'
    element = waitForXpath("//div[contains(@class,'visible active') and contains(@class,'small')]//button[contains(text(),'" + pdf_name + "')]", 15)
    element.click()
    waitForXpath("//div[@class='header' and contains(text(),'" + pdf_name + "')]")
    # close window
    waitForXpath("//div[text() = '" + pdf_name + "']/../i", 10).click()
    waitForXpath("//button[text() = '" + pdf_name + "']/../../../../i", 10).click()
    #TBD: verify pdf text (iframe)

def test_tools_search_export_to_xlsx_01():
    #  https://github.com/ispras/lingvodoc-react/issues/224
    login(admin)
    open_initial_page()
    time.sleep(0.5)
    submenu('Tools', 'Search and map’s creating')
    elt = waitForXpath("//input[@placeholder='Search string...']", 20)
    elt.clear()
    elt.send_keys("кожа")
    waitForXpathDisappear("//*[contains(text(), 'Loading additional filter data...')]", 20)
    waitForXpath("//label[text() =  'Export to XLSX']", 10).click()
    assert_xpath_absents("//div[starts-with(@class,'ui red message')]", timeout=10)

def test_export_to_xlsx_02():
    #  https://github.com/ispras/lingvodoc-react/issues/224
    open_initial_page()
    submenu('Tools', 'Search and map’s creating')
    waitForXpath("//button[text() = 'Select languages']", 15).click()
    # Uncheck all languages
    waitForXpath("//div[contains(@class, 'checkbox')]/label[. = 'Check all']").click()
    uncheck_all = get_element("//div[contains(@class, 'checked')]/label[. = 'Check all']")
    # uncheck_all if the checkbox is checked now
    if uncheck_all:
        uncheck_all.click()
    #expand Uralic and select Khanty
    waitForXpath("//div[@class = 'search-language-tree__items']//div[text() = 'Uralic']/../button[contains(@class, 'search-language-tree__button_collapse')]", 10).click()
    waitForXpath("//div[text() = 'Khanty']/../div[1]", 10).click()
    click_button_in_dialog('Close')
    elt = waitForXpath("//input[@placeholder='Search string...']", 20)
    elt.clear()
    elt.send_keys("кожа")
    waitForXpath("//label[text() =  'Export to XLSX']", 10).click()
    assert_xpath_absents("//div[starts-with(@class,'ui red message')]", timeout=10)

def test_get_link_to_search_results():
    #393
    open_initial_page()
    submenu('Tools', 'Search and map’s creating')
    elt = waitForXpath("//input[@placeholder='Search string...']", 20)
    elt.clear()
    elt.send_keys("something_that_cannot_be_found")
    waitForXpath("//button[text() =  'Search']", 10).click()
    element = waitForXpath("//div[contains(text(),'Found')]", 15)
    assert_equal('Found 0 results, 0 on map', element.text)
    waitForXpath("//button[contains(text(),'Get link to search results')]", 15).click()
    #verify that link is created
    time.sleep(1) #do not remove
    waitForXpath("//div[contains(text(),'Link to search results:')]", 15)
    link_text = waitForXpath("//div[contains(text(),'Link to search results:')]/a").text
    waitForXpath("//div[contains(text(),'Link to search results:')]/a", 15).click()
    time.sleep(1) #do not remove
    element = waitForXpath("//div[contains(text(),'Found')]", 15)
    assert_equal('Found 0 results, 0 on map', element.text)
    #verify that url is changed after clicking on the link
    new_url = config.driver.current_url
    assert_equal(link_text, new_url)

def test_xlsx_exported_search_results():
    # https://github.com/ispras/lingvodoc-react/issues/922
    open_initial_page()
    submenu('Tools', 'Search and map’s creating')
    elt = waitForXpath("//input[@placeholder='Search string...']", 20)
    elt.clear()
    elt.send_keys("^\wā")
    waitForXpathDisappear("//*[contains(text(), 'Loading additional filter data...')]", 20)
    waitForXpath("//label[text() = 'Export to XLSX']", 5).click()
    waitForXpath("//button[@class = 'ui basic primary button' and text() = 'Search']", 5).click()
    url = waitForXpath("//a[text() = 'XLSX-exported search results']", 20).get_attribute('href')

    response = (

        requests.head(
            url,
            allow_redirects = True,
            verify = False))

    assert_equal(response.status_code, 200)

def test_not_mapped_results():
    # https://github.com/ispras/lingvodoc-react/issues/892
    text_to_search = 'сабельник'
    config.driver.get(server_url + '/map_search')
    time.sleep(1)
    assert_is_none(get_element("//div[contains(@class, 'positive message')]"), "Some search results before search")
    waitForXpath("//div/input[@placeholder = 'Search string...']", before=2).send_keys(text_to_search)
    waitForClickableXpath("//div/button[text() = 'Search']").click()
    waitForXpath("//div[contains(@class, 'positive message')]", 10, before=2)
    assert_xpath_absents("//div[contains(@class, 'positive message')]/div[text() = 'Found 0 results, 0 on ']", 0,
                       "The result should not be empty")

#TBD:
#add more verification points
#click point on the map - no files
#Search1, Search2 (colors + Both results on the same map)

#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_dictionaries_display_mode():
    #open dictionaries page
    open_lang_db_dictionaries()
    #Verify options
    waitForXpath("//div/label[text() = 'By Languages']", 60)
    waitForXpath("//div/label[text() = 'By Grants']")
    waitForXpath("//div/label[text() = 'By Organizations']")

def test_dictionaries_sorting():
    #Sort by Organizations #441
    #Selecting by Organizations
    waitForXpath("//div/label[text() = 'By Organizations']").click()
    #Verifying Display mode By Organization
    organization_to_verify_en = 'Institute of Language, Literature and History KarRC RAS'
    waitForXpath("//div/a[contains(text(), '" + organization_to_verify_en + "')]", 10)
    #Selecting by Languages to run following tests
    waitForXpath("//div/label[text() = 'By Languages']").click()
    assert_equal(len(get_elements("//div[contains(text(),'" + organization_to_verify_en + "')]")), 0, "Organizations should be invisible")

def test_languages_list():
    waitForXpath("//div//input/../div[text() = 'Start typing language name']")
    #Verify list of languages (e.g.): Dolgan [4
    waitForXpath("//li/button[contains(text(), 'Dolgan [')]", 10)
    
def test_dictionaries_list():
    #verify list of dictionaries
    waitForXpath("//div/a[contains(@class, 'item') and contains(text(), 'Dictionaries')]", 10).click()
    dict_to_verify = 'Škotowo dialect of Primorije Korø-mar language  - speaker: Witalij W. Lee, né 1947. recorded in 2017 by Paulina Lee in Habarowsk'
    waitForXpath("//li/div/span[contains(text(), '" + dict_to_verify + "')]", 10)

def test_navigation_to_dictionary():
    waitForXpath("//div/a[contains(@class, 'item') and contains(text(), 'Table of contents')]", 10).click()
    #click any language in the list, verify navigation
    waitForXpath("//li/button[contains(text(), 'Dolgan [')]").click()
    #verify that dictionary is highlighted
    waitForXpath("//li[contains(@class, 'highlighted')]/span[text() = 'Dolgan']")
    #navigation - Up
    waitForXpath("//div/button[text() = 'Up']").click()
    #TBD: verify that Up is not visible(@class does not contain 'back-top-button_show')

def test_filter_language():
    #type language
    lang = 'De'
    lang_field = waitForXpath("//form/div/div/input")
    lang_field.clear()
    lang_field.send_keys(lang)
    time.sleep(1) #do not remove
    waitForXpath("//input/..//span[text() = 'Hor Udege']")
    waitForXpath("//input/..//span[text() = 'Southern Udege']")
    waitForXpath("//input/..//span[text() = 'Udeghe']")
    #select it from the list
    element = waitForXpath("//input/..//span[text() = 'Udeghe']")
    ActionChains(config.driver).move_to_element(element).click().perform()
    #verify navigation
    waitForXpath("//li[contains(@class, 'highlighted')]/span[text() = 'Udeghe']")

#https://github.com/ispras/lingvodoc-react/issues/123
def test_dict_menu_overlapping():
    cdriver().get(server_url + '/dictionaries_all')
    waitForXpath("//a[text() = 'Table of contents']", 15)
    waitForXpath("//input[@class = 'search']").send_keys('Ket', Keys.ENTER)
    #reduce window size
    tab = waitForXpath("//div[@class = 'dictionaries-tabs']")
    cdriver().set_window_size(tab.rect['width'], tab.rect['height'])
    #scroll the element close to the window bottom edge and click it
    item = waitForXpath("//li[@class = 'node_dict']", 30)  # the first of found dictionaries
    cdriver().execute_script('return arguments[0].scrollIntoView(false);', item)
    time.sleep(1)
    item.find_element(By.XPATH, "//div[contains(@class, 'lingvo-dropdown-inline_perspectives')]").click()
    #check the menu position
    menu = waitForXpath("//div[@class = 'menu transition visible']")
    menu_bottom = menu.rect['y'] + menu.rect['height']
    cdriver().maximize_window()
    assert menu_bottom < tab.rect['height'], "Menu is overlapped by the window edge"

#TBD: add more tests 
# click Lingvodoc 3.0  
#logout and test filter_language


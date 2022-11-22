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


search_string_01 = 'я̄нна'
meaning_01_upper_case = 'Мама'
meaning_01_lower_case = 'мама'
field_01 = 'Meaning'
field_02 = 'Mord'

#https://github.com/ispras/lingvodoc-react/issues/739
def test_deselect_search_field():
    submenu('Tools', 'Search and map’s creating')
    waitForXpath("//h3[text() = 'Search']", 15)
    #select something in AND block
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(field_01)
    waitForXpath("//div[contains(@class, 'visible menu')]//span[text() = '" + field_01 + "']").click()
    #verify 
    waitForXpath("//input[@class = 'search']/../div[text() = '" + field_01 + "']")
    #remove the selected by clciking [x]
    waitForXpath("//input[@class = 'search']/../div[text() = '" + field_01 + "']/../i[contains(@class, 'clear')]").click()
    waitForXpathDisappear("//input[@class = 'search']/../div[text() = '" + field_01 + "']")

#https://github.com/ispras/lingvodoc-react/issues/740
def test_result_lexical_entry():
    #select item in Field of AND block
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(field_02)
    maps_search(search_string_01)
    #Uralic > Saami > Ter Saami
    waitForXpath("//span[text() = 'Uralic']")
    #expand
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    waitForXpath("//span[text() = 'Saami']")
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    waitForXpath("//span[text() = 'Ter Saami']")
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    dict_name = 'Dictionary of Ter Saami language'
    waitForXpath("//span[text() = '" + dict_name + "']")
    waitForXpath("//div/button[@aria-label='Expand'][1]").click()
    waitForXpath("//a[contains(text(),'" + Lexical_entries + "')]").click()
    #verify view published active
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='active item' and contains(text(), 'View published')]")
    #verify found word
    waitForXpath("//td[3]//li//span[text()='" + meaning_01_upper_case + "']")
    #activate Edit tab
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='item' and contains(text(), 'Edit')]").click()
    #verify
    waitForXpath("//td[4]//li//div//span[text()='" + meaning_01_upper_case + "']")
    waitForXpath("//td[11]//li//div//span[contains(text(), '" + meaning_01_lower_case + "')]")
    #activate Publish tab
    waitForXpath("//div[contains(@class, 'tabular menu')]//a[@class='item' and contains(text(), 'Publish')]").click()
    #verify
    waitForXpath("//td[3]//li//div//span[text()='" + meaning_01_upper_case + "']")
    waitForXpath("//td[10]//li//div//span[contains(text(), '" + meaning_01_lower_case + "')]")


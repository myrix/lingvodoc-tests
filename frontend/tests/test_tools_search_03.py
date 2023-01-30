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

search_string_01 = 'ам'


#https://github.com/ispras/lingvodoc-react/issues/742
def test_deselect_search_field():
    submenu('Tools', 'Search and map’s creating')
    waitForXpath("//h3[text() = 'Search']", 15)
    set_text("//input[@placeholder='Search string...']", search_string_01)
    #select Sub string
    waitForXpath("//div[text() = 'Full string']").click()
    time.sleep(1)
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Sub string']").click()
    waitForXpath("//button[text() = 'Search']", 8).click()
    waitForXpath("//div[contains(text(),'Found')]", 60)

#https://github.com/ispras/lingvodoc-react/issues/824
def tests_grammar_selection():
    waitForXpath("//div[contains(@class, 'additional-filter__button-group')]/button[text() = 'Grammar']").click()
    waitForXpath("//div[contains(@class, 'grammar-filter__buttons')]/button[text() = 'Uncheck all']", before=1).click()
    waitForXpath("//div[text() = 'Mood / Form']/..//label[. = 'affirmative']", before=1).click()
    waitForXpath("//div[contains(@class, 'additional-filter__modal')]//button[text() = 'Close']").click()
    waitForXpath("//div[contains(@class, 'additional-filter__info')]/button[text() = 'Show']").click()
    waitForXpath("//div[contains(.,'Grammar:')]//span[contains(.,'Mood / Form: affirmative')]")

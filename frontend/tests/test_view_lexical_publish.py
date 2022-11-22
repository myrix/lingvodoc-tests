#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

def test_lex_publish_entities():
    # https://github.com/ispras/lingvodoc-react/issues/228
    logout()
    login(admin, password)
    dictionary = 'Dictionary of the Written Record “The Life of St. Theodore: In the Votyak Language of the Elabuga Dialect”  (1913)'
    open_lexical_view(dictionary)
    waitForXpath("//div/a[contains(text(),'Publish')]").click()
    time.sleep(1) # do not remove
    #modify any checkbox to make Publish Entires enabled
    
    checkbox_to_modify = 'Галатия'
    search_for(checkbox_to_modify)
    #deactivate checkbox for a word if it is active (unpublish)
    if len(get_elements("//td[1]//span[text() = '" + checkbox_to_modify + "']/../div[contains(@class,'checked fitted checkbox')]")) > 0:
        waitForXpath("//td[1]//span[text() = '" + checkbox_to_modify + "']/../div[contains(@class,'checked fitted checkbox')]").click()

    wait_for_successful_click("//div/button[contains(text(),'Publish Entities')]", 30)
    #verify dialog appears
    waitForXpath("//div[contains(@class,'visible active')]/div[@class = 'header' and contains(text(), 'Publish Entities')]", 10)
    #select user
    user_name_to_select = 'Безенова Мария Петровна'
    waitForXpath("//div[contains(@class,'visible active')]//form//label[text() = '" + user_name_to_select + "']", 30).click()
    #click Publish for Word
    waitForXpath("//div[contains(@class,'visible active')]//td[text() = 'Word']/../td[3]/button[text() = 'Publish']", 30).click()
    time.sleep(2) # do not remove
    #verify "Updated 1 entity" message
    waitForXpath("//div[text()='Updated 1 entity.']")

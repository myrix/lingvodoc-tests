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


def test_lex_publish_entities():
    # https://github.com/ispras/lingvodoc-react/issues/228
    logout()
    login(admin, password)
    dictionary = u'Dictionary of the Written Record “The Life of St. Theodore: In the Votyak Language of the Elabuga Dialect”  (1913)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[contains(text(),'Publish')]"))).click()
    time.sleep(1) # do not remove
    #modify any checkbox to make Publish Entires enabled
    checkbox_to_modify = u'Галатия'
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//tbody//tr/td[1]//div[text() = '" + checkbox_to_modify + "']/div[contains(@class,'checkbox')]"))).click()
    wait_for_successful_click("//div/button[contains(text(),'Publish Entities')]", 10)
    #verify dialog appears
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div[@class = 'header' and contains(text(), 'Publish Entities')]")))
    #select user
    user_name_to_select = u'Безенова М. П.'
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//form//label[text() = '" + user_name_to_select + "']"))).click()
    #click Publish for Word
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//td[text() = 'Word']/../td[3]/button[text() = 'Publish']"))).click()
    time.sleep(1)
    #verify "Updated 1 entity" message
    msg_text = WebDriverWait(config.driver, 10).until(EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'message') and contains(text(), 'Updated')]"))).text
    assert_in('Updated 1 entity.', msg_text)

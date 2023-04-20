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


def test_corpora_all_open():
    #open dictionaries page
    open_lang_db_corpora_all()
    waitForXpath("//h2[text() = 'Language corpora']", 20)

def test_corpora_languages_list():
    waitForXpath("//div//input/../div[text() = 'Start typing language name']")
    #Verify list of languages (e.g.): Yakut [1]
    waitForXpath("//li/button[contains(text(), 'Yakut [')]", 10)
    
def test_corpora_list():
    waitForXpath("//div/a[contains(@class, 'item') and contains(text(), 'Corpora')]", 10).click()
    corpora_to_verify = 'Библия. Книга премудрости Иисуса, сына Сирахова (на якутском языке)  (корпус)'
    waitForXpath("//li/div/span[contains(text(), '" + corpora_to_verify + "')]", 10)

def test_navigation_to_corpora():
    waitForXpath("//div/a[contains(@class, 'item') and contains(text(), 'Table of contents')]", 10).click()
    #click any language in the list, verify navigation
    waitForXpath("//li/button[contains(text(), 'Yakut [')]").click()
    #verify that corpora is highlighted
    waitForXpath("//li[contains(@class, 'highlighted')]/span[text() = 'Yakut']")
    #navigation - Up
    waitForXpath("//div/button[text() = 'Up']").click()

def test_filter_language():
    #type language
    lang = 'De'
    lang_field = waitForXpath("//form/div/div/input")
    lang_field.clear()
    lang_field.send_keys(lang)
    time.sleep(1) #do not remove
    waitForXpath("//form/div/div/input/..//div[1]/span[text() = 'Sаmargа Udege']")
    waitForXpath("//form/div/div/input/..//div[2]/span[text() = 'Udeghe']")
    #select it from the list
    element = waitForXpath("//form/div/div/input/..//div/span[text() = 'Udeghe']")
    ActionChains(config.driver).move_to_element(element).click().perform()
    #verify navigation
    waitForXpath("//li[contains(@class, 'highlighted')]/span[text() = 'Udeghe']")

#https://github.com/ispras/lingvodoc-react/issues/621
def test_column_width():
    logout()
    login(admin)
    cdriver().get(server_url + '/dictionary/3428/6/perspective/3428/9/edit')
    waitForXpath("//button[text() = 'Add lexical entry']", 10)
    most_right_btns = get_elements("//div[contains(@class, 'lingvo-parser-buttons-group')]/button[last()]")
    right_end = get_element("//table/tbody/tr/td[4]").rect['x']
    for btn in most_right_btns:
        #print(btn.rect['x'] + btn.rect['width'], right_end)
        assert btn.rect['x'] + btn.rect['width'] < right_end, "Button is cut by the next column edge"

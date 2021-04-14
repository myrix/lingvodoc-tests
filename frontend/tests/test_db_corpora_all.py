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
    waitForXpath("//div[text() = 'Language corpora']", 15)

def test_corpora_languages_list():
    waitForXpath("//div/h3[text() = 'Select language']")
    #TBD: Verify 'Start typing language name
    #Verify list of languages (e.g.): Yakut [1]
    waitForXpath("//li/button[contains(text(), 'Yakut [')]", 10)
    
def test_corpora_list():
    corpora_to_verify = u'Библия. Книга премудрости Иисуса, сына Сирахова (на якутском языке)  (корпус)'
    waitForXpath("//li/span[contains(text(),'" + corpora_to_verify + "')]", 10)

def test_navigation_to_corpora():
    #click any language in the list, verify navigation
    waitForXpath("//li/button[contains(text(), 'Yakut [')]").click()
    #verify that corpora is highlighted
    waitForXpath("//li[contains(@class, 'highlighted')]/span[text() = 'Yakut']")
    #navigation - Up
    waitForXpath("//div/button[text() = 'Up']").click()

def test_filter_language():
    #type language
    lang = u'De'
    lang_field = waitForXpath("//form/div/div/input")
    lang_field.clear()
    lang_field.send_keys(lang)
    time.sleep(1) #do not remove
    waitForXpath("//form/div/div/input/..//div[1][text() = 'Sаmargа Udege']")
    waitForXpath("//form/div/div/input/..//div[2][text() = 'Udeghe']")
    #select it from the list
    element = waitForXpath("//form/div/div/input/..//div[text() = 'Udeghe']")
    ActionChains(config.driver).move_to_element(element).click().perform()
    #verify navigation
    waitForXpath("//li[contains(@class, 'highlighted')]/span[text() = 'Udeghe']")



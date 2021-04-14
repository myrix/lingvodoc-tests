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

def test_to_rus():
    #select Russian language
    waitForXpath("//div/div[text() = 'Languages (English)']", 10).click()
    rus = u'Russian (Русский)'
    waitForXpath("//div/div[@class = 'item' and text() = '"+ rus +"']").click()

    #verify  menu
    verify_rus_lang_menu = u'Languages (Russian (Русский))'
    waitForXpath("//div/div[text() = '" + verify_rus_lang_menu + "']", 30)

    #verify Tools icon-menu
    verify_rus_tools = u'Инструменты'
    waitForXpath("//div[@class = 'top-section-selector_icon']/div/label[text() = '" + verify_rus_tools + "']", 8)
    
    #verify Grants icon-menu
    verify_rus_grants = u'Гранты'
    waitForXpath("//div[@class = 'top-section-selector_icon']/div/label[text() = '" + verify_rus_grants + "']", 8)

    #verify dashboard icon-menu
    verify_rus_dashboard = u'Панель управления'
    waitForXpath("//div[@class = 'top-section-selector_icon']/div/label[text() = '" + verify_rus_dashboard + "']", 8)

    #verify Start typing language name
    open_lang_db_dictionaries()
    waitForXpath("//input[@placeholder = '" + Start_typing_language_name + "']", 30)

    #verify list of languages
    verify_rus_lang = u'Финский [1]'
    waitForXpath("//li/button[text() = '" + verify_rus_lang + "']", 30)

    #verify dictionaries
    verify_rus_dict = u'Словарь восточного диалекта финского языка (г. Йоэнсуу)'
    waitForXpath("//span[@class = 'dict-name' and text() = '" + verify_rus_dict + "']", 30)

#TBD: switch to English





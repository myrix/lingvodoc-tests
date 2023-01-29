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
    waitForXpath("//div[contains(@class, 'top_menu__item_locale')]/div[text() = ' Eng']", 10).click()
    rus = 'Russian (Русский)'
    waitForXpath("//div/div[@class = 'item' and text() = '"+ rus +"']").click()

    #verify  menu
    waitForXpath("//div[contains(@class, 'top_menu__item_locale')]/div[text() = ' Rus']", 30)

    #verify Tools icon-menu
    verify_rus_tools = 'Инструменты'
    waitForXpath("//div[@class = 'top-section-selector_icon']//a/label[text() = '" + verify_rus_tools + "']", 8)
    
    #verify Grants icon-menu
    verify_rus_grants = 'Гранты'
    waitForXpath("//div[@class = 'top-section-selector_icon']//a/label[text() = '" + verify_rus_grants + "']", 8)

    #verify dashboard icon-menu
    verify_rus_dashboard = 'Панель управления'
    waitForXpath("//div[@class = 'top-section-selector_icon']//a/label[text() = '" + verify_rus_dashboard + "']", 8)

    #verify Start typing language name
    submenu('Языковые базы данных', 'Словари')
    waitForXpath("//div[contains(@class, 'langs-search-field')]/div[text() = 'Начните вводить название языка']", 30)

    #verify list of languages
    verify_rus_lang = 'Финский [1]'
    waitForXpath("//li/button[text() = '" + verify_rus_lang + "']", 30).click()

    #verify dictionaries
    verify_rus_dict = 'Словарь восточного диалекта финского языка (г. Йоэнсуу)'
    waitForXpath("//span[contains(@class, 'dict-name') and text() = '" + verify_rus_dict + "']", 30)

#TBD: switch to English





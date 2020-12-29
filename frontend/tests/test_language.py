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
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Languages (English)']"))).click()
    rus = u'Russian (Русский)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[@class = 'item' and text() = '"+ rus +"']"))).click()

    #verify  menu
    verify_rus_lang_menu = u'Languages (Russian (Русский))'
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = '" + verify_rus_lang_menu + "']")))

    #verify Tools icon-menu
    verify_rus_tools = u'Инструменты'
    WebDriverWait(config.driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = '" + verify_rus_tools + "']")))
    
    #verify Grants icon-menu
    verify_rus_grants = u'Гранты'
    WebDriverWait(config.driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = '" + verify_rus_grants + "']")))

    #verify dashboard icon-menu
    verify_rus_dashboard = u'Панель управления'
    WebDriverWait(config.driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = '" + verify_rus_dashboard + "']")))

    #verify Start typing language name
    open_lang_db_dictionaries()
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder = '" + Start_typing_language_name + "']")))

    #verify list of languages
    verify_rus_lang = u'Финский [1]'
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//li/button[text() = '" + verify_rus_lang + "']")))

    #verify dictionaries
    verify_rus_dict = u'Словарь восточного диалекта финского языка (г. Йоэнсуу)'
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//span[@class = 'dict-name' and text() = '" + verify_rus_dict + "']")))

#TBD: switch to English





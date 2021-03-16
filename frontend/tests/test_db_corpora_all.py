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
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Language corpora']")))

def test_corpora_languages_list():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/h3[text() = 'Select language']")))
    #TBD: Verify 'Start typing language name
    #Verify list of languages (e.g.): Yakut [1]
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//li/button[contains(text(), 'Yakut [')]")))
    
def test_corpora_list():
    corpora_to_verify = u'Библия. Книга премудрости Иисуса, сына Сирахова (на якутском языке)  (корпус)'
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + corpora_to_verify + "')]")))

def test_navigation_to_corpora():
    #click any language in the list, verify navigation
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/button[contains(text(), 'Yakut [')]"))).click()
    #verify that corpora is highlighted
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[contains(@class, 'highlighted')]/span[text() = 'Yakut']")))
    #navigation - Up
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[text() = 'Up']"))).click()

def test_filter_language():
    #type language
    lang = u'De'
    lang_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form/div/div/input")))
    lang_field.clear()
    lang_field.send_keys(lang)
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form/div/div/input/..//div[1][text() = 'Sаmargа Udege']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form/div/div/input/..//div[2][text() = 'Udeghe']")))
    #select it from the list
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//form/div/div/input/..//div[text() = 'Udeghe']")))
    ActionChains(config.driver).move_to_element(element).click().perform()
    #verify navigation
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[contains(@class, 'highlighted')]/span[text() = 'Udeghe']")))



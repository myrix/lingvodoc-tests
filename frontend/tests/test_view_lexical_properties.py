#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_lexical_properties():
    # https://github.com/ispras/lingvodoc-react/issues/249
    logout()
    login(admin, password)
    dictionary = u'Конкорданс Жития св. Феодора на вотском языке елабужского наречия (1913)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Lexical Entries')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(),\"'Lexical Entries' properties...\")]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), \"Lexical Entries' properties\")]/../div[*]/"
                                                                                       "div[text()='Translations']/../"
                                                                                       "div[text()='Fields']")))

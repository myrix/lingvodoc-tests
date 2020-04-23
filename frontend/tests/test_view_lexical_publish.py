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
    logout()
    login(admin, password)
    dictionary = u'Конкорданс Жития св. Феодора на вотском языке елабужского наречия (1913)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[contains(text(),'Publish')]"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div/button[contains(text(),'Publish Entities')]"))).click()
    #verify dialog appears
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div[@class = 'header' and contains(text(), 'Publish Entities')]")))

   #TBD: complete this operation

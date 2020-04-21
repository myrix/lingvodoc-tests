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

def test_lex_cognate_analysis():
    dictionary = u'Dictionary of Izhma dialect of Komi-Zyrian language'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(), 'Word')]")))
    open_tools(Cognate_analysis)    
    WebDriverWait(config.driver, 25).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, 120).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    text_to_verify = 'XLSX-exported analysis results'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[contains(text(), '" + text_to_verify + "')]")))
    text_to_verify = u'ЭТИМОЛОГИЧЕСКИЙ АНАЛИЗ'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//pre[contains(text(), '" + text_to_verify + "')]")))
    #TBD: add more verification points




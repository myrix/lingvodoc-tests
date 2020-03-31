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

def test_phonemic_open_dialog():
    dictionary = u'Dictionary of Forest dialect of Enets language (1970)'
    open_lexical_view(dictionary)
    open_tools(Phonemic_analysis)
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div//div[contains(@class,'visible active')]/div[@class = 'header' and text() = '" + Phonemic_analysis + "']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Phonemic  transcription']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Close']")))
    #TBD: add more verification points

def test_phonemic_compute():
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    element = WebDriverWait(config.driver, 45).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    assert_in('text entities analysed):', element.text)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]/../div/pre")))
    text_to_verify = u'ФОНЕТИЧЕСКИЙ АНАЛИЗ'
    assert_in(text_to_verify, element.text)
    text_to_verify = u'Распределение гласных:'
    assert_in(text_to_verify, element.text)
    text_to_verify = '#____:  + +   + + + + +   + + +  + + +'
    assert_in(text_to_verify, element.text)
    text_to_verify = u'Распределение согласных:'
    assert_in(text_to_verify, element.text)
    text_to_verify = '#____:  + + + +   + + + + +    + +   +   + +          +'

def test_phonemic_close_dialog():    
    #close dialog by clicking on [x]
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()  

#TBD: add more verification points


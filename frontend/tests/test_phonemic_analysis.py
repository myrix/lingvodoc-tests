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
    dictionary = 'Dictionary of Forest dialect of Enets language (1970)'
    open_lexical_view(dictionary)
    open_tools(Phonemic_analysis)
    waitForXpath("//div//div[contains(@class,'visible active')]/div[@class = 'header' and text() = '" + Phonemic_analysis + "']", 10)
    waitForXpath("//div/div[text() = 'Phonemic  transcription']")
    waitForXpath("//div[@class='actions']//button[text() = 'Close']", 10)
    #TBD: add more verification points

def test_phonemic_compute():
    click_button_in_dialog('Compute')
    element = waitForXpath("//h3[contains(text(), 'Analysis results')]", 45)
    assert_in('text entities analysed):', element.text)
    element = waitForXpath("//h3[contains(text(), 'Analysis results')]/../div/pre")
    text_to_verify = 'ФОНЕТИЧЕСКИЙ АНАЛИЗ'
    assert_in(text_to_verify, element.text)
    text_to_verify = 'Распределение гласных:'
    assert_in(text_to_verify, element.text)
    text_to_verify = '#____:  + +   + + + + +   + + +  + + +'
    assert_in(text_to_verify, element.text)
    text_to_verify = 'Распределение согласных:'
    assert_in(text_to_verify, element.text)
    text_to_verify = '#____:  + + + +   + + + + +    + +   +   + +          +'

def test_phonemic_close_dialog():    
    #close dialog by clicking on [x]
    waitForXpath("//i[contains(@class, 'close icon')]").click()  

#TBD: add more verification points


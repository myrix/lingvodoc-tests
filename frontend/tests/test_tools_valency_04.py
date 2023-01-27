#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

perspective_01 = 'Altaic languages › Turkic languages › Bashkir › Southern dialectal group › Dim Baškir › Әкиəт (vil. Klyashevo) › Әкиəт'
perspective_02 = 'Altaic languages › Turkic languages › Yakut › Glossed corpus "Tubelteler" on Sakha language  › Khalandaar tubeltelere (calendar of events)'
perspective_03 = 'Uralic › Mari › Meadow Mari › Corpus of Mari literary language (M. A. Klyucheva) › Марийский корпус (М. А. Ключева)'
perspective_04 = 'Altaic languages › Turkic languages › Yakut › Glossed corpus "Tubelteler" on Sakha language  › Khalandaar tubeltelere (calendar of events)'
perspective_05 = 'Uralic › Permian › Udmurt › Букварь для вотяцких детей Сарапульского уезда (1882) › Глоссированный текст'

#https://github.com/ispras/lingvodoc-react/issues/664

def test_create_valency_data_01():
    open_tools_valency()
    create_valency_data(perspective_01)
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_equal(text_to_verify, 'Instances (1-9/9):')

def test_create_valency_data_02():
    open_initial_page()
    submenu('Tools', 'Verb valency')
    time.sleep(2) #do not remove
    create_valency_data(perspective_02)
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_equal(text_to_verify, 'Instances (1-25/100):')
    #pagination click the 3d page
    waitForXpath("(//a[@type='pageItem'])[3]").click()
    time.sleep(1) # do not remove
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]").text
    assert_equal(text_to_verify, 'Instances (51-75/100):')

def test_create_valency_data_03():
    open_initial_page()
    submenu('Tools', 'Verb valency')
    time.sleep(2) #do not remove
    create_valency_data(perspective_03)
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_equal(text_to_verify, 'Instances (1-25/5103):')

#https://github.com/ispras/lingvodoc-react/issues/749
def test_create_valency_data_04():
    open_initial_page()
    submenu('Tools', 'Verb valency')
    time.sleep(2) #do not remove
    create_valency_data(perspective_04)
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_equal(text_to_verify, 'Instances (1-25/100):')

#https://github.com/ispras/lingvodoc-react/issues/750
def test_create_valency_data_05():
    open_initial_page()
    submenu('Tools', 'Verb valency')
    time.sleep(2) #do not remove
    create_valency_data(perspective_05)
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_equal(text_to_verify, 'Instances (1-25/401):')
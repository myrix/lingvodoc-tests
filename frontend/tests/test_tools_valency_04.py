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

#https://github.com/ispras/lingvodoc-react/issues/664

def test_open_tools_valency():
    submenu('Tools', 'Verb valency')
    time.sleep(2) #do not remove
    config.driver.refresh() #workaround
    time.sleep(1)
    waitForXpath("//div[text() = 'Please select perspective.']", 60)

def test_create_valency_data_01():
    waitForXpath("//div[text() = 'Please select perspective.']").click()
    time.sleep(1)
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(perspective_01, Keys.ENTER)
    time.sleep(1)
    
    #click Create valency button if it is avaiable
    if len(get_elements("//*[contains(text(), 'Create valency data')]")) > 0:
        waitForXpath("//*[contains(text(), 'Create valency data')]").click()

    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_equal(text_to_verify, 'Instances (1-9/9):')

def test_create_valency_data_02():
    open_initial_page()
    submenu('Tools', 'Verb valency')
    time.sleep(2) #do not remove
    waitForXpath("//div[text() = 'Please select perspective.']").click()
    time.sleep(1)
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(perspective_02, Keys.ENTER) #668
    time.sleep(1)
    #click Create valency button if it is avaiable
    if len(get_elements("//*[contains(text(), 'Create valency data')]")) > 0:
        waitForXpath("//*[contains(text(), 'Create valency data')]").click()
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_equal(text_to_verify, 'Instances (1-25/100):')

def test_create_valency_data_03():
    open_initial_page()
    submenu('Tools', 'Verb valency')
    time.sleep(2) #do not remove
    waitForXpath("//div[text() = 'Please select perspective.']").click()
    time.sleep(1)
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(perspective_03, Keys.ENTER) #684
    time.sleep(1)
    #click Create valency button if it is avaiable
    if len(get_elements("//*[contains(text(), 'Create valency data')]")) > 0:
        waitForXpath("//*[contains(text(), 'Create valency data')]").click()
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_equal(text_to_verify, 'Instances (1-25/5103):')


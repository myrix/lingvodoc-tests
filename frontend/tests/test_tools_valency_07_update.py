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

perspective_01 = 'Altaic languages › Turkic languages › Yakut › The corpus is glossed "Tolko" ("Fate") in the Yakut language › The corpus is glossed "Tolko" ("Fate") in the Yakut language'

#https://github.com/ispras/lingvodoc-react/issues/767
#https://github.com/ispras/lingvodoc-react/issues/663
def test_update_valency():
    open_tools_valency()
    create_valency_data(perspective_01)
    #click Create valency button if it is avaiable
    if len(get_elements("//*[contains(text(), 'Update valency data')]")) > 0:
        waitForXpath("//*[contains(text(), 'Update valency data')]").click()
        time.sleep(1) #do not remove
        waitForXpathDisappear("//*[contains(text(), 'Update valency data...')]", 15)
        #verify message
        waitForXpath("//div[contains(@class,'ui green') and text()='Updated valency data.']", 60)
    
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]", 20).text
    assert_in('Instances (1-25', text_to_verify)
    


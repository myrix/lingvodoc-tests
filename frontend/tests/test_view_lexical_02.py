#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *


def test_cognates_add_connection_default_search_01():
    # https://github.com/ispras/lingvodoc-react/issues/248
    open_initial_page()
    dictionary = 'Dictionary of the Written Record “God’s Law: Picture Book for Young Children. In the Votyak Language of the Glazov Dialect”, (1912)'
    open_lexical_view(dictionary)
    waitForXpath("//div[contains(@class,'ui tabular')]/a[contains(text(),'Edit')]", 15).click()
    search_for('январь')
    waitForXpath("//td//span[text()='январь']", 60) #wait for word to appear on the top
    waitForXpath("//button[text()=\"Cognates\"]", 15).click()
    waitForXpath("//div[text()='Grouping tag']", 15)
    waitForXpath("//a[text()='Add connection']", 15).click()
    
    waitForXpath("//i[contains(@class, 'lingvo-icon_search2')]", 60).click()
    check_text_of_element(xpath="//a[starts-with(text(),'Paradigms')]",
                          timeout=60,
                          regex='Paradigms: ((\d)+ result\(s\))?$',
                          assert_msg='Can not find string like "Paradigms: 1 result(s)"')

def test_cognates_add_conn_default_search_01_close():
    # close window
    waitForXpath("//i[contains(@class,'close icon')]", 15).click()

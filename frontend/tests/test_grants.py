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


def test_grants_open():
    click_menu('Grants')
    text_to_verify = 'Project funded by grants'
    waitForXpath("//h3[text() = '" + text_to_verify + "']", 15)
    waitForXpath("//a/label[text() = 'Grants']", 2)
    waitForXpath("//a/label[text() = 'Off-grant projects']", 2)

def test_authors_grants():    
    assert_in(RFBR_14_06_00271, waitForXpath("//li[1]").text)
    assert_in(RFH_15_04_00361, waitForXpath("//li[2]").text)
    assert_in(RSF_15_18_00044, waitForXpath("//li[3]").text)
    assert_in(RSF_17_18_01649, waitForXpath("//li[4]").text)
    assert_in(RFBR_18_012_00119, waitForXpath("//li[5]").text)
    assert_in(RSF_18_18_00501, waitForXpath("//li[6]").text)
    assert_in(Gov_2016_220_05_150, waitForXpath("//li[7]").text)
    assert_in(RSF_20_18_00403, waitForXpath("//li[8]").text)
    assert_in(RF_MD_7005_2015_6, waitForXpath("//li[9]").text)

def test_grants_submenu_open():
    open_initial_page()
    submenu('Grants', 'Grants')
    time.sleep(1)
    waitForXpath("//table/tbody/tr[2]/td[position() = 6 and text() = '2015.01.01']")
    waitForXpath("//table/tbody/tr[2]/td[position() = 7 and text() = '2017.01.31']")

#https://github.com/ispras/lingvodoc-react/issues/487
def test_table_width():
    table_width = waitForXpath("//table").rect['width']
    space_width = waitForXpath("//div[@class = 'background-content']").rect['width']
    assert space_width > table_width, "The table does not fit in the window"

def test_off_grants_submenu_open():
    open_initial_page()
    submenu('Grants', 'Off-grant projects')
    text_to_verify = 'Dictionaries created out of grant'
    waitForXpath("//h2[text() = '" + text_to_verify + "']", 30)

#TBD: 
# veification with ru locale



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
    text_to_verify = u'Project funded by grants'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//h3[text() = '" + text_to_verify + "']")))
    WebDriverWait(config.driver, 2).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Grants']")))
    WebDriverWait(config.driver, 2).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Off-grant projects']")))

def test_authors_grants():    
    assert_in(RFH_15_04_00361, WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[1]"))).text)
    assert_in(RSF_15_18_00044, WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[2]"))).text)
    assert_in(RSF_17_18_01649, WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[3]"))).text)
    assert_in(RFBR_18_012_00119, WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[4]"))).text)
    assert_in(RSF_18_18_00501, WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[5]"))).text)
    assert_in(Gov_2016_220_05_150, WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[6]"))).text)
    assert_in(RSF_20_18_00403, WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[7]"))).text)
    assert_in(RF_MD_7005_2015_6, WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li[8]"))).text)

def test_grants_submenu_open():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Grants']/../a"))).click()
    time.sleep(1)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/tbody/tr[1]/td[position() = 6 and text() = '2015.01.01']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/tbody/tr[1]/td[position() = 7 and text() = '2017.01.31']")))

def test_off_grants_submenu_open():
    open_initial_page()
    click_menu('Grants')
    #invoke Off-grant projects submenu
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Off-grant projects']/../a"))).click()
    text_to_verify = u'Dictionaries created out of grant'
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = '" + text_to_verify + "']")))

#TBD: 
# veification with ru locale



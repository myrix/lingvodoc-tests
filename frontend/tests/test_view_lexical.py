#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from nose.tools import *
sys.path.append('./config')
import config
from config import *
   
def test_open_lexical_view():
    #verify list of dictionaries
    dict_to_verify = u'Materials of P. S. Pallas on dialects of the Ostyak (Ket) language: Yenisei district'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div/div[text()='View (2)']")))
    #click view ->Lexical Entries
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div/div[text()='View (2)']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Lexical Entries']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Paradigms']")))

    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Lexical Entries']"))).click()
    #TBD: add verification points
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Lexical Entries']")))
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[@class = 'active item' and contains(text(),'View published')]")))
    assert_equal('View published (278)', element.text)

def test_lexical_header():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    #TBD: add more verification points
"""
def test_lexical_body(): 
    text_to_verify = u'беи̇'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr/td[2]/ul/li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'дух'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr/td[3]/ul/li[text() = '" + text_to_verify + "']")))
    #TBD: add more verification points
"""
def test_order_meaning():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//th//li[contains(text(),'Meaning')]/span/i[1]"))).click()
    text_to_verify = u'обча'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[2]/td[2]/ul/li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'баран'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[2]/td[3]/ul/li[text() = '" + text_to_verify + "']")))


#TBD: add more tests 
#order
#filter
#pages
#Lexical Entries -> commands ('Lexical Entries' roles... etc)
#Tests for Edit, Publish etc tabs
#Add lexical entry
#Remove Lexical entry
#Merge Lexical entries   


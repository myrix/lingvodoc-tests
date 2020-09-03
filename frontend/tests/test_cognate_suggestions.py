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

def test_lex_cognate_sugg_no_compute():
    dictionary = u'Materials of P. S. Pallas on dialects of the Ostyak (Ket) language: Yenisei district'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_suggestions)
    text_to_verify1 = 'Selected dictionary group doesn'
    text_to_verify2 = 't have multiple dictionaries with selected cognate grouping field present, cognate analysis is impossible.'
    WebDriverWait(config.driver, 40).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(),'" + text_to_verify1 +"')]")))
    WebDriverWait(config.driver, 40).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(),'" + text_to_verify2 +"')]")))
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Close']"))).click()
    #TBD: verify that Compute is disabled
    # -Cognate analysis, Cognate multi-language reconstruction, Cognate multi-language suggesions, Cognate reconstruction, Cognate suggestions

def test_lex_cognate_suggestions():
    #Go to initial page with languages
    open_initial_page()
    dictionary = u'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_suggestions)    
    #add more verification points

def test_lex_cognate_sugg_compute_yukonda():
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    #verify Analysis results (13 dictionaries, 863 cognate groups and 2439 transcriptions analysed):
    element = WebDriverWait(config.driver, 45).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    assert_in('dictionaries', element.text)
    assert_in('cognate groups and', element.text)
    assert_in('transcriptions analysed):', element.text)
    #add more verification points #171

def test_lex_cognate_sugg_connect():
    #unselect source perspective word
    source_perspective_word = u'один (первый) вариант 2ʼ (Dictionary of Yukonda dialect of Mansi - Lexical Entries)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), '" + source_perspective_word + "')]"))).click()
    time.sleep(1) #do not remove
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='ui segment' and position()=2]//button[text() = 'Connect']")))
    scroll_to(element)
    element.click()
    time.sleep(1) #do not remove
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui header']/../div[2]//div[1][@class = 'item']")))
    assert_in('left', element.text)
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui header']/../div[2]//div[2][@class = 'item']")))
    assert_in('connect', element.text) #connecting, then connected
    #TBD: add more points for verification

def test_lex_cognate_sugg_connect_closedialog():    
    #close dialog by clicking on [x]
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()  

def test_lex_cognate_sugg_unselect_match():
    open_initial_page()
    dictionary = u'Dictionary of Livvik dialect in Finland'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_suggestions)    
    #deselect Match transtlations
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Match translations')]"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, 60).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    #TBD: verify numbers 
    #close dialog by clicking on [x]
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()

def test_compute_nizyam_pagination():
    open_initial_page()
    dictionary = u'Dictionary of Nizyam dialect of the Khanty language'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_suggestions)    
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, 120).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    #verify pagination
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'ui pagination menu')]")))
    attribute_value = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'ui pagination menu')]/a[1]"))).get_attribute("aria-label")
    assert_in("First item", attribute_value)
    attribute_value = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'ui pagination menu')]/a[3][@class = 'active item']"))).get_attribute("value")
    assert_in("1", attribute_value)
    #verify perspective word on the first page
    source_perspective_word = u'радоваться|радость|радоватьсяʼ (Dictionary of Nizyam dialect of the Khanty language - Lexical Entries)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), '" + source_perspective_word + "')]")))
    assert_equal(len(config.driver.find_elements_by_xpath("//label[contains(text(), '" + source_perspective_word + "')]")), 1, "perspective word should be found")
    #click 4 page
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'ui pagination menu')]/a[6]"))).click()
    attribute_value = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'ui pagination menu')]/a[6][@class = 'active item']"))).get_attribute("value")
    assert_in("4", attribute_value)
    assert_equal(len(config.driver.find_elements_by_xpath("//label[contains(text(), '" + source_perspective_word + "')]")), 0, "perspective word should not be found")
    assert_equal(len(config.driver.find_elements_by_xpath("//div[contains(@class, 'ui pagination menu')]")), 2, "There should be 2 pagination menus")
    #close dialog by clicking on [x]
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()

def test_cognate_sugg_unauth_user():
    config.driver.get("http://lingvodoc.ispras.ru/dictionary/3151/24308/perspective/3151/24309/view")
    time.sleep(5) #do not remove
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_suggestions)
    #verify message
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'header' and text() = 'Unauthorized user']")))
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    #verify too long message #270
    #WebDriverWait(config.driver, 1000).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]/../div/pre[contains(text(), 'Skipping text output, too long.')]")))
    #close dialog by clicking on [x]
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()

#TBD: add more tests
#Find a dictionary and verify text: 'Perspective does not have any grouping fields, cognate analysis is impossible.'
#only 2 checkboxes available, deselect one word Verify that Connect is disabled. 



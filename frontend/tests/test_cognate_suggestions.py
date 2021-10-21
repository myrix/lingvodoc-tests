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
    logout()
    login(admin, password) #login as admin to see all Tools commands #387
    dictionary = 'Materials of P. S. Pallas on dialects of the Ostyak (Ket) language: Yenisei district'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_suggestions)
    text_to_verify1 = 'Selected dictionary group doesn'
    text_to_verify2 = 't have multiple dictionaries with selected cognate grouping field present, cognate analysis is impossible.'
    waitForXpath("//span[contains(text(),'" + text_to_verify1 +"')]", 40)
    waitForXpath("//span[contains(text(),'" + text_to_verify2 +"')]", 40)
    waitForXpath("//button[contains(@class,'ui negative') and text() = 'Close']", 10).click()
    #TBD: verify that Compute is disabled
    # -Cognate analysis, Cognate multi-language reconstruction, Cognate multi-language suggesions, Cognate reconstruction, Cognate suggestions

def test_lex_cognate_suggestions():
    #Go to initial page with languages
    open_initial_page()
    dictionary = 'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_suggestions)    
    #add more verification points

def test_lex_cognate_sugg_compute_yukonda():
    waitForXpath("//button[text() = 'Compute']", 10).click()
    #verify Analysis results (13 dictionaries, 863 cognate groups and 2439 transcriptions analysed):
    element = waitForXpath("//h3[contains(text(), 'Analysis results')]", 70)
    assert_in('dictionaries', element.text)
    assert_in('cognate groups and', element.text)
    assert_in('transcriptions analysed):', element.text)
    #add more verification points #171

def test_lex_cognate_sugg_connect():
    #unselect source perspective word
    source_perspective_word = 'один (первый) вариант 1ʼ (Dictionary of Yukonda dialect of Mansi - Lexical Entries)'
    waitForXpath("//label[contains(text(), '" + source_perspective_word + "')]").click()
    time.sleep(1) #do not remove
    element = waitForXpath("//div[@class='ui segment' and position()=2]//button[text() = 'Connect']")
    scroll_to(element)
    element.click()
    time.sleep(1) #do not remove
    element = waitForXpath("//div[@class = 'ui header']/../div[2]//div[1][@class = 'item']", 10)
    assert_in('left', element.text)
    element = waitForXpath("//div[@class = 'ui header']/../div[2]//div[2][@class = 'item']", 10)
    assert_in('connect', element.text) #connecting, then connected
    #TBD: add more points for verification

def test_lex_cognate_sugg_connect_closedialog():    
    #close dialog by clicking on [x]
    waitForXpath("//i[contains(@class, 'close icon')]").click()  

def test_lex_cognate_sugg_unselect_match():
    open_initial_page()
    dictionary = 'Dictionary of Livvik dialect in Finland'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_suggestions)    
    #deselect Match transtlations
    waitForXpath("//label[contains(text(), 'Match translations')]").click()
    waitForXpath("//button[text() = 'Compute']", 10).click()
    waitForXpath("//h3[contains(text(), 'Analysis results')]", 80)
    #TBD: verify numbers
    #close dialog by clicking on [x]
    waitForXpath("//i[contains(@class, 'close icon')]").click()

def test_compute_nizyam_pagination():
    open_initial_page()
    dictionary = 'Dictionary of Nizyam dialect of the Khanty language'
    open_lexical_view(dictionary)
    waiting_for_table_to_appear()
    open_tools(Cognate_suggestions)    
    waitForXpath("//button[text() = 'Compute']", 10).click()
    waitForXpath("//h3[contains(text(), 'Analysis results')]", 120)
    #verify pagination
    waitForXpath("//div[contains(@class, 'ui pagination menu')]")
    attribute_value = waitForXpath("//div[contains(@class, 'ui pagination menu')]/a[1]").get_attribute("aria-label")
    assert_in("First item", attribute_value)
    attribute_value = waitForXpath("//div[contains(@class, 'ui pagination menu')]/a[3][@class = 'active item']").get_attribute("value")
    assert_in("1", attribute_value)
    #verify perspective word on the first page
    source_perspective_word = 'радоваться|радостьʼ (Dictionary of Nizyam dialect of the Khanty language - Lexical Entries)'
    waitForXpath("//label[contains(text(), '" + source_perspective_word + "')]")
    assert_equal(len(get_elements("//label[contains(text(), '" + source_perspective_word + "')]")), 1, "perspective word should be found")
    #click 4 page
    waitForXpath("//div[contains(@class, 'ui pagination menu')]/a[6]").click()
    attribute_value = waitForXpath("//div[contains(@class, 'ui pagination menu')]/a[6][@class = 'active item']").get_attribute("value")
    assert_in("4", attribute_value)
    assert_equal(len(get_elements("//label[contains(text(), '" + source_perspective_word + "')]")), 0, "perspective word should not be found")
    assert_equal(len(get_elements("//div[contains(@class, 'ui pagination menu')]")), 2, "There should be 2 pagination menus")
    #close dialog by clicking on [x]
    waitForXpath("//i[contains(@class, 'close icon')]").click()

def test_cognate_sugg_unauth_user():
    config.driver.get("http://lingvodoc.ispras.ru/dictionary/3151/24308/perspective/3151/24309/view")
    time.sleep(5) #do not remove
    waitForXpath("//th/ul/li/label[contains(text(),'Word')]", 30)
    #verify that there is no Cognate suggestions in Tools menu for unauth user #387
    element = waitForXpath("//div[contains(text(), 'Tools')]/../i", 10)
    scroll_to(element)
    waitForXpath("//div[contains(text(), 'Tools')]/../i", 10).click()
    time.sleep(1) #do not remove
    assert_equal(len(get_elements("//div[contains(text(), '"+ Cognate_suggestions +"')]")), 0, "Cognate suggestions command should not be available")


#TBD: add more tests
#Find a dictionary and verify text: 'Perspective does not have any grouping fields, cognate analysis is impossible.'
#only 2 checkboxes available, deselect one word Verify that Connect is disabled. 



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
    source_perspective_word = u'aol ʽодин (первый) вариант 2ʼ (Dictionary of Yukonda dialect of Mansi - Lexical Entries)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), '" + source_perspective_word + "')]"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='ui segment' and position()=3]//button[text() = 'Connect']"))).click()
    time.sleep(1) #do not remove
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '31')]")))
    assert_in('31 left', element.text)
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '31')]/../div[2]")))
    assert_in('1 connected', element.text)
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '31')]/../div[3]")))
    assert_in('2 invalidated', element.text)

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
    element = WebDriverWait(config.driver, 60).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    #TBD: verify numbers 
    #close dialog by clicking on [x]
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()

def test_lex_cognate_sugg_compute_nizyam():
    open_initial_page()
    dictionary = u'Dictionary of Nizyam dialect of the Khanty language'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_suggestions)    
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    element = WebDriverWait(config.driver, 120).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    #TBD verify number of languages etc
    #close dialog by clicking on [x]
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()

#TBD: add more tests
#Find a dictionary and verify text: 'Perspective does not have any grouping fields, cognate analysis is impossible.'
#only 2 checkboxes available, deselect one word Verify that Connect is disabled. 



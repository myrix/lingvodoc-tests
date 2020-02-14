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

def test_lex_cognate_sugg_no_grouping():
    dictionary = u'Materials of P. S. Pallas on dialects of the Ostyak (Ket) language: Yenisei district'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_suggestions)    
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Perspective does not have any grouping fields, cognate analysis is impossible.']")))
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
    element = WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Analysis results')]")))
    assert_equal('Analysis results (13 dictionaries, 863 cognate groups and 2439 transcriptions analysed):', element.text)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '39')]")))
    assert_equal('39 suggestions', element.text)
    #add more verification points #171

def test_lex_cognate_sugg_connect():
    #unselect source perspective word
    source_perspective_word = u'anɕər ʽпередний зуб (у хищников)ʼ (Dictionary of Yukonda dialect of Mansi - Lexical Entries)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), '" + source_perspective_word + "')]"))).click()
    #click the second Connect 
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui segment' and position() = 2]//button[text() = 'Connect']"))).click()
    time.sleep(1) #do not remove
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '38')]")))
    assert_equal('38 left', element.text)
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '38')]/../div[2]")))
    assert_equal('1 connected', element.text)

def test_lex_cognate_sugg_connect_invalid():    
    #click Connect in the 3d segment for aol ʽодин (первый) вариант 2ʼ (Dictionary of Yukonda dialect of Mansi - Lexical Entries)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "(//button[text() = 'Connect'])[2]")))
    scroll_to(element)
    element.click()
    #verify    
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '35')]")))
    assert_equal('35 left', element.text)
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '35')]/../div[2]")))
    assert_equal('2 connected', element.text)
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '35')]/../div[3]")))
    assert_equal('2 invalidated', element.text)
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
    assert_equal('Analysis results (3 dictionaries, 519 cognate groups and 899 transcriptions analysed):', element.text)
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
    assert_equal('Analysis results (25 dictionaries, 1352 cognate groups and 4004 transcriptions analysed):', element.text)
    #close dialog by clicking on [x]
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()

def test_lex_cognate_sugg_accept_all():
    open_initial_page()
    dictionary = u'Dictionary of Yukonda dialect of Mansi'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    open_tools(Cognate_suggestions)    
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Compute']"))).click()
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '39')]")))
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Connect all selected']")))
    scroll_to(element)
    element.click()
    time.sleep(1)
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '31')]")))
    #TBD: add more verification points



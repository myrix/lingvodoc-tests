#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config
from config import *

def test_dashboard_create_corpus_open():
    click_menu('Dashboard')
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Create corpus']/../a"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 40).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui header' and text() = 'Please, select the parent language']")))

def test_select_parent_language():
    #verify languages loaded
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Uralic']/../..//button[text() = 'Select']"))).click()
    #verify Next Step appeared
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[@class = 'ui blue fluid button' and text() = 'Next Step']"))).click()
    #verify that corpus name abd metadata is opened
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Fill metadata information']")))

def test_corpus_name_and_metadata():
    #add more translation click Add button
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add']"))).click()
    #enter translation field
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui action input']/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_translation")
    
    #verify that Expedition is ON by default
    class_attr = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Expedition']/.."))).get_attribute("class")
    assert_in("ui checked radio checkbox", class_attr)
    #verify that Expedition is OFF by default
    class_attr = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Archive']/.."))).get_attribute("class")
    assert_in("ui radio checkbox", class_attr)
    #enter Authors
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Authors']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Authors")
    input_field.send_keys(Keys.RETURN)
    #workaround to get out of expanded menu
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Authors']"))).click()
    
    #enter Human settlement
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Human settlement']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Human settlement")
    input_field.send_keys(Keys.RETURN)
    
    #enter Years
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Years']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Years")
    input_field.send_keys(Keys.RETURN)
    """#TBD: uncomment after #351 is fixed
    #enter Title of the work
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Title of the work']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Title of the work")
    input_field.send_keys(Keys.RETURN)
    #enter Genre
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Genre']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Genre")
    input_field.send_keys(Keys.RETURN)
    #enter Time of writing
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Time of writing']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Time of writing")
    input_field.send_keys(Keys.RETURN)
    #enter Quantitative characteristic
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Quantitative characteristic']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Quantitative characteristic")
    input_field.send_keys(Keys.RETURN)
    #enter Bibliographic data of the source
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Bibliographic data of the source']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Bibliographic data of the source")
    input_field.send_keys(Keys.RETURN)
    #enter Translator
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Translator']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Translator")
    input_field.send_keys(Keys.RETURN)
    #enter Bibliographic data of the translation
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Bibliographic data of the translation']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_Bibliographic data of the translation")
    input_field.send_keys(Keys.RETURN)
    """
    #verify Next Step appeared
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[@class = 'ui blue fluid button' and text() = 'Next Step']"))).click()
    #verify that add perspective is opened
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Add one or more perspectives']")))

def test_corpus_perspective_add():
    #add perspective
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add perspective']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add']"))).click()
    #enter perspective translation field
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui action input']/input")))
    input_field.clear()
    input_field.send_keys("Test_corpus_perspective translation")
    #verify Create appeared
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[@class = 'ui blue fluid button' and text() = 'Create']"))).click()
    #verify that corpus created
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Corpus created']")))

def test_corpus_open_created():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[text() = 'here']"))).click()
    #verify that page with Edit, Add lexical entry button opens
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add lexical entry']")))
    #TBD: add more verification points (names etc) Uralic - Test_translation - Test_perspective translation

def test_delete_created_corpus():
    corpus_name = u'Test_corpus_translation'
    delete_corpus(corpus_name)


#TBD: 
# add more verification points



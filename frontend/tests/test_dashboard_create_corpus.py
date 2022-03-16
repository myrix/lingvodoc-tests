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

date_stamp = str(datetime.datetime.now())[-4:]
corpus_name_01 = "Test_corpus_translation" + date_stamp
corpus_perspective_name_01 = "Test_corpus perspective" + date_stamp

def test_dashboard_create_corpus_open():
    submenu('Dashboard', 'Create corpus')
    time.sleep(1) #do not remove
    waitForXpath("//div[contains(@class,'ui header') and text() = 'Please, select the parent language']", 40)

def test_select_parent_language():
    #verify languages loaded
    waitForXpath("//span[text() = 'Uralic']/../..//button[text() = 'Select']", 25).click()
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    #verify that corpus name abd metadata is opened
    waitForXpath("//div[text() = 'Fill metadata information']")

def test_corpus_name_and_metadata():
    #add more translation click Add button
    waitForXpath("//button[text() = 'Add']").click()
    #enter translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(corpus_name_01)
    
    #verify that Expedition is ON by default
    class_attr = waitForXpath("//label[text() = 'Expedition']/..").get_attribute("class")
    assert_in("ui checked radio checkbox", class_attr)
    #verify that Expedition is OFF by default
    class_attr = waitForXpath("//label[text() = 'Archive']/..").get_attribute("class")
    assert_in("ui radio checkbox", class_attr)
    #enter Authors
    input_field = waitForXpath("//label[text() = 'Authors']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Authors")
    input_field.send_keys(Keys.RETURN)
    #workaround to get out of expanded menu
    waitForXpath("//label[text() = 'Authors']").click()
    
    #enter Human settlement
    input_field = waitForXpath("//label[text() = 'Human settlement']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Human settlement")
    input_field.send_keys(Keys.RETURN)
    
    #enter Years
    input_field = waitForXpath("//label[text() = 'Years']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Years")
    input_field.send_keys(Keys.RETURN)
    """#TBD: uncomment after #351 is fixed
    #enter Title of the work
    input_field = waitForXpath("//label[text() = 'Title of the work']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Title of the work")
    input_field.send_keys(Keys.RETURN)
    #enter Genre
    input_field = waitForXpath("//label[text() = 'Genre']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Genre")
    input_field.send_keys(Keys.RETURN)
    #enter Time of writing
    input_field = waitForXpath("//label[text() = 'Time of writing']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Time of writing")
    input_field.send_keys(Keys.RETURN)
    #enter Quantitative characteristic
    input_field = waitForXpath("//label[text() = 'Quantitative characteristic']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Quantitative characteristic")
    input_field.send_keys(Keys.RETURN)
    #enter Bibliographic data of the source
    input_field = waitForXpath("//label[text() = 'Bibliographic data of the source']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Bibliographic data of the source")
    input_field.send_keys(Keys.RETURN)
    #enter Translator
    input_field = waitForXpath("//label[text() = 'Translator']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Translator")
    input_field.send_keys(Keys.RETURN)
    #enter Bibliographic data of the translation
    input_field = waitForXpath("//label[text() = 'Bibliographic data of the translation']/../div/input")
    input_field.clear()
    input_field.send_keys("Test_corpus_Bibliographic data of the translation")
    input_field.send_keys(Keys.RETURN)
    """
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    #verify that add perspective is opened
    waitForXpath("//div[text() = 'Add one or more perspectives']")

def test_corpus_perspective_add():
    #add perspective
    waitForXpath("//button[text() = 'Add perspective']").click()
    waitForXpath("//button[text() = 'Add']").click()
    #enter perspective translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(corpus_perspective_name_01)
    #verify Create appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Create']").click()
    #verify that corpus created
    waitForXpath("//div[text() = 'Corpus created']")

def test_corpus_open_created():
    waitForXpath("//a[text() = 'here']").click()
    #verify that page with Edit, Add lexical entry button opens
    waitForXpath("//button[text() = 'Add lexical entry']", 10)
    #TBD: add more verification points (names etc) Uralic - Test_translation - Test_perspective translation

def test_delete_created_corpus():
    delete_corpus(corpus_name_01)


#TBD: 
# add more verification points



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

def test_dashboard_create_dictionary_open():
    click_menu('Dashboard')
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Create dictionary']/../a"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui header' and text() = 'Please, select the parent language']")))

def test_select_parent_language():
    #verify languages loaded
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Uralic']/../..//button[text() = 'Select']"))).click()
    time.sleep(1)
    #verify Next Step appeared
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[@class = 'ui blue fluid button' and text() = 'Next Step']"))).click()
    time.sleep(1)
    #verify that dictionary name abd metadata is opened
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Fill metadata information']")))

def test_dictionary_name_and_metadata():
    #add more translation click Add button
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add']"))).click()
    time.sleep(1)
    #enter translation field
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui action input']/input")))
    input_field.clear()
    input_field.send_keys("Test_translation")

    #verify that Expedition is ON by default
    class_attr = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Expedition']/.."))).get_attribute("class")
    assert_in("ui checked radio checkbox", class_attr)
    #verify that Expedition is OFF by default
    class_attr = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Archive']/.."))).get_attribute("class")
    assert_in("ui radio checkbox", class_attr)
    #enter Authors
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Authors']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_Authors")
    input_field.send_keys(Keys.RETURN)
    #enter Interrogator
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Interrogator']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_Interrogator")
    input_field.send_keys(Keys.RETURN)
    #enter Informant
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Informant']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_Informant")
    input_field.send_keys(Keys.RETURN)
    #enter Human settlement
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Human settlement']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_Human settlement")
    input_field.send_keys(Keys.RETURN)
    #enter Years
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Years']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_Years")
    input_field.send_keys(Keys.RETURN)
    #enter Processing
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Processing']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_Processing")
    input_field.send_keys(Keys.RETURN)
    #enter Type of discourse
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Type of discourse']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_Type of discourse")
    input_field.send_keys(Keys.RETURN)
    #enter Type of speech
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Type of speech']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_Type of speech")
    input_field.send_keys(Keys.RETURN)
    #enter Speech genre
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'Speech genre']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_Speech genre")
    input_field.send_keys(Keys.RETURN)
    #enter The theme of the text
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//label[text() = 'The theme of the text']/../div/input")))
    input_field.clear()
    input_field.send_keys("Test_The theme of the text")
    input_field.send_keys(Keys.RETURN)
    time.sleep(1)
    #verify Next Step appeared
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[@class = 'ui blue fluid button' and text() = 'Next Step']"))).click()
    time.sleep(1)
    #verify that add perspective is opened
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Add one or more perspectives']")))

def test_dictionary_perspective_add():
    #add perspective
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add perspective']"))).click()
    time.sleep(1)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add']"))).click()
    time.sleep(1)
    #enter perspective translation field
    input_field = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui action input']/input")))
    input_field.clear()
    input_field.send_keys("Test_perspective translation")
    #verify Create appeared
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[@class = 'ui blue fluid button' and text() = 'Create']"))).click()
    time.sleep(1)
    #verify that dictionary created
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Dictionary created']")))

def test_dictionary_open_created():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[text() = 'here']"))).click()
    time.sleep(1)
    #verify that page with Edit, Add lexical entry button opens
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add lexical entry']")))
    #TBD: add more verification points (names etc) Uralic - Test_translation - Test_perspective translation

def test_delete_created_dictionary():
    dictionary_name = u'Test_translation'
    delete_dictionary(dictionary_name)


#TBD: 
# add more verification points



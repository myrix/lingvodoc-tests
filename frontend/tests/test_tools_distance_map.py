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

def distance_map_select_dictionary(dictionary):
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dictionary + "')]")))
    #click Select dictionary
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dictionary + "')]/..//a//button"))).click()
    time.sleep(1)
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui massive label' and text() = '" + dictionary + "']")))

def test_open_tools_distance_map():
    click_menu('Tools')
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Distance map']/../a"))).click()
    time.sleep(1) #do not remove    
    WebDriverWait(config.driver, 40).until(EC.visibility_of_element_located((By.XPATH, "//h1[text() = 'Select a dictionary for analysis']")))

def test_select_dictionary_list():
    dictionary = u'Dictionary Upper Pelym dialect of Mansi language, author priest K.Slovcov,  1905'
    distance_map_select_dictionary(dictionary)
    #verify list of dictionaries - 5
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(),'Dictionary of Mansi language, compiled by archpriest Simeon Cherkalov (Solikamsk city, 1783)')]")))


#TBD: add more scenario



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
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//h1[text() = '" + dictionary + "']")))

def expand_node_in_dictionary_tree(node_to_expand):
    scroll_to(WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'search-language-tree']//div[text() = '" + node_to_expand + "']"))))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'search-language-tree']//div[text() = '" + node_to_expand + "']/..//button"))).click()
    time.sleep(1)


def test_open_tools_distance_map():
    click_menu('Tools')
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Distance map']/../a"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 80).until(EC.visibility_of_element_located((By.XPATH, "//h1[text() = 'Select a dictionary for analysis']")))

dictionary = u'Dictionary Upper Pelym dialect of Mansi language, author priest K.Slovcov,  1905'
dictionary_to_select_01 = u'Dictionary of Mansi language, compiled by archpriest Simeon Cherkalov (Solikamsk city, 1783)'

def test_select_dictionary_list():
    distance_map_select_dictionary(dictionary)
    #TBD: verify list, search etc

def test_select_1_dictionary_map():
    #uncheck all button
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Uncheck all']"))).click()
    time.sleep(1)
    #expand the tree Uralic - Mansi - Western dialect
    expand_node_in_dictionary_tree('Uralic')
    expand_node_in_dictionary_tree('Mansi')
    expand_node_in_dictionary_tree('Western dialect')
    #select checkbox for 1 dictionary
    scroll_to(WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//em[contains(text(),'" + dictionary_to_select_01 + "')]"))))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//em[contains(text(),'" + dictionary_to_select_01 + "')]/../../..//div"))).click()
    #click Next
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//a//button[text() = 'Next']"))).click()
    #verify dots' titles on the map #388
    dot = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div/img[1][contains(@class,'leaflet-marker-icon leaflet-zoom-animated leaflet-interactive')]")))
    assert_in(dictionary_to_select_01, dot.get_attribute("title"), "dots should contains title")
    dot2 = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/img[2][contains(@class,'leaflet-marker-icon leaflet-zoom-animated leaflet-interactive')]")))
    assert_in(dictionary, dot2.get_attribute("title"), "dots should contains title")

def test_select_1_dictionary_map_admin():
    logout()
    login(admin, password)
    click_menu('Tools')
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Distance map']/../a"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 80).until(EC.visibility_of_element_located((By.XPATH, "//h1[text() = 'Select a dictionary for analysis']")))
    distance_map_select_dictionary(dictionary)
    #uncheck all button
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Uncheck all']"))).click()
    time.sleep(1)
    #expand the tree Uralic - Mansi - Western dialect
    expand_node_in_dictionary_tree('Uralic')
    expand_node_in_dictionary_tree('Mansi')
    expand_node_in_dictionary_tree('Western dialect')
    #select checkbox for 1 dictionary
    scroll_to(WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//em[contains(text(),'" + dictionary_to_select_01 + "')]"))))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//em[contains(text(),'" + dictionary_to_select_01 + "')]/../../..//div"))).click()
    #click Next
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//a//button[text() = 'Next']"))).click()
    #verify dots' titles on the map
    dot = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div/img[1][contains(@class,'leaflet-marker-icon leaflet-zoom-animated leaflet-interactive')]")))
    assert_in(dictionary_to_select_01, dot.get_attribute("title"), "dots should contains title")
    dot2 = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/img[2][contains(@class,'leaflet-marker-icon leaflet-zoom-animated leaflet-interactive')]")))
    assert_in(dictionary, dot2.get_attribute("title"), "dots should contains title")


#TBD: add more scenario



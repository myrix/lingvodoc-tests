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

dictionary = u'Dictionary Upper Pelym dialect of Mansi language, author priest K.Slovcov,  1905'
dictionary_to_select_01 = u'Dictionary of Mansi language, compiled by archpriest Simeon Cherkalov (Solikamsk city, 1783)'

def distance_map_select_dictionary(dictionary):
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]", 20)
    #click Select dictionary
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]/..//a//button", 3).click()
    time.sleep(1)
    waitForXpath("//h1[text() = '" + dictionary + "']", 20)

def expand_node_in_dictionary_tree(node_to_expand):
    scroll_to(waitForXpath("//div[@class = 'search-language-tree']//div[text() = '" + node_to_expand + "']"), 3)
    waitForXpath("//div[@class = 'search-language-tree']//div[text() = '" + node_to_expand + "']/..//button", 3).click()
    time.sleep(1)


def test_distance_map_unavailable_for_nonadmin():
    click_menu('Tools')
    #verify that distance map is not available for non-admin user #388
    assert_equal(len(get_elements("//div[@class = 'img-block']//p[text() = 'Distance map']")), 0, "Distance map should not be available for non-admin user")

def test_select_1_dictionary_map_admin():
    logout()
    login(admin, password)
    click_menu('Tools')
    #click Distance map
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Distance map']/../a").click()
    time.sleep(1) #do not remove
    waitForXpath("//h1[text() = 'Select a dictionary for analysis']", 80)
    distance_map_select_dictionary(dictionary)
    #TBD: verify list, search etc
    #uncheck all button
    waitForXpath("//button[text() = 'Uncheck all']", 10).click()
    time.sleep(1)
    #expand the tree Uralic - Mansi - Western dialect
    expand_node_in_dictionary_tree('Uralic')
    expand_node_in_dictionary_tree('Mansi')
    expand_node_in_dictionary_tree('Western dialect')
    #select checkbox for 1 dictionary
    scroll_to(waitForXpath("//em[contains(text(),'" + dictionary_to_select_01 + "')]"))
    waitForXpath("//em[contains(text(),'" + dictionary_to_select_01 + "')]/../../..//div").click()
    #click Next
    waitForXpath("//a//button[text() = 'Next']", 3).click()
    #verify dots' titles on the map
    dot = waitForXpath("//div/img[1][contains(@class,'leaflet-marker-icon leaflet-zoom-animated leaflet-interactive')]", 15)
    assert_in(dictionary_to_select_01, dot.get_attribute("title"), "dots should contains title")
    dot2 = waitForXpath("//div/img[2][contains(@class,'leaflet-marker-icon leaflet-zoom-animated leaflet-interactive')]")
    assert_in(dictionary, dot2.get_attribute("title"), "dots should contains title")


#TBD: add more scenario



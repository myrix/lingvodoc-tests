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


#logout
def test_open_maps_search():
    logout()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'top_menu')]/div[1]/div[text() = 'Maps']"))).click()
    #select Storage submenu
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Search']"))).click()
    #TBD: add more verification points

def test_search_01():
    #search for: Категориальое ударение
    search_string = u'Категориальое ударение'
    maps_search(search_string)
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Found ')]")))
    assert_equal('Found 1 results on map', element.text)

def test_view_lexical_entry():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Uralic']")))
    #expand
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[@aria-label='Expand'][1]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Udmurt']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[@aria-label='Expand'][1]"))).click()
    dict_name = 'Dictionary of middle dialect of the Udmurt language (village Vylyngurt Syumsinsky District)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = '" + dict_name + "']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[@aria-label='Expand'][1]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[contains(text(),'" + Lexical_entries + "')]"))).click()
    #TBD: add table verification
    time.sleep(2) #do not remove
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/button[text() = '" + Cancel + "']"))).click()

def test_map_point():
    #zoom out and click on the mark on the map
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//a[@class='leaflet-control-zoom-out']"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'leaflet-marker-icon')]/span"))).click()
    time.sleep(1) #do not remove
    #TBD: add more verification points

def test_open_pdf():
    pdf_name = u'Информация о д. Вылынгурт.pdf'
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active') and contains(@class,'small')]//button[contains(text(),'" + pdf_name + "')]")))
    element.click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='header' and contains(text(),'" + pdf_name + "')]")))
    #TBD: verify pdf text (iframe)

#TBD:
#add more verification points
#click point on the map - no files

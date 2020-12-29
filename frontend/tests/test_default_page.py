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


def test_initial_page():
    #verify available menues
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Languages databases']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Tools']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Dashboard']")))    
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Grants']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Lingvodoc creators']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Support']")))

def test_submenu_langauage_db():
    click_menu('Languages databases')
    #verify submenus
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Dictionaries']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Language corpora']")))

def test_submenu_tools():
    config.driver.back()
    time.sleep(1)
    click_menu('Tools')
    #verify submenus
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Maps']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Search']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Storage']")))
    assert_equal(len(config.driver.find_elements_by_xpath("//div[@class = 'img-block']//p[text() = 'Distance map']")), 0, "Distance map should not be available for non-admin user") #388 
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Languages']")))

def test_submenu_dashboard():
    config.driver.back()
    time.sleep(1)
    click_menu('Dashboard')
    #verify submenus
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Dictionaries']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Create dictionary']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Create corpus']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Corpora']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Import Dialeqt dictionary']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Import Starling dictionaries']")))

def test_submenu_grants():
    config.driver.back()
    time.sleep(1)
    click_menu('Grants')
    #verify submenus
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Grants']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Off-grant projects']"))) #extra space in class

def test_submenu_authors():
    config.driver.back()
    time.sleep(1)
    click_menu('Lingvodoc creators')

def test_submenu_support():
    config.driver.back()
    time.sleep(1)
    click_menu('Support')
    #verify submenus
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Help']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Desktop']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Version']")))

#TBD: logout, verify no Dashboard


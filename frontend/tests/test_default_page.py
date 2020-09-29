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

def click_menu(menu_name):
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = '" + menu_name + "']/../a"))).click()


def test_initial_page():
    #verify available menues
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Languages databases']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Tools']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Dashboard']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = 'Authors']")))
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
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Distance map']")))    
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

def test_submenu_authors():
    config.driver.back()
    time.sleep(1)
    click_menu('Authors')
    #verify submenus
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'block img-block']//p[text() = 'Grants and organizations']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'block off-grant img-block']//p[text() = 'Off-grant projects']")))

def test_submenu_support():
    config.driver.back()
    time.sleep(1)
    click_menu('Support')
    #verify submenus
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Help']")))
    WebDriverWait(config.driver, 3).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Desktop']")))

#TBD: logout, verify no Dashboard


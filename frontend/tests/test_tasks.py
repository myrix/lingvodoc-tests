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

def test_open_tasks_panel():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Tasks']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h3[text() = 'No background tasks']")))
    #verify tasks panel visibility
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h3[text() = 'No background tasks']/..")))
    assert_in('visible', element.get_attribute("class"))
    assert_equal(len(config.driver.find_elements_by_xpath("//div[@class='pushable']/div[contains(@class,'visible')]")), 1, "sidebar should be visible")
    #verify double angle
    double_angle = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h3[text() = 'No background tasks']/../i")))
    assert_in('angle', double_angle.get_attribute("class"))
    assert_in('double', double_angle.get_attribute("class"))

def test_close_tasks():
    #close tasks sidebar by clicking on Tasks menu
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Tasks']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='pushable']")))
    assert_equal(len(config.driver.find_elements_by_xpath("//div[@class='pushable']/div[contains(@class,'visible')]")), 0, "sidebar should be invisible")

def test_open_close_tasks_by_angle():
    #open tasks sidebar
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[text() = 'Tasks']"))).click()
    time.sleep(1)
    assert_equal(len(config.driver.find_elements_by_xpath("//div[@class='pushable']/div[contains(@class,'visible')]")), 1, "sidebar should be visible")
    #close tasks sidebar by clicking on angle
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h3[text() = 'No background tasks']/../i"))).click()
    assert_equal(len(config.driver.find_elements_by_xpath("//div[@class='pushable']/div[contains(@class,'visible')]")), 0, "sidebar should be invisible")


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


def add_lexical_property_column(column_name):
    num_of_columns = len(config.driver.find_elements_by_xpath("//div[text() = 'Fields']/../div[5]/div/div[*]"))
    time.sleep(5)  # do not delete
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add new column']"))).click()
    start = time.time()
    # wait for a new column appear
    while time.time() - start < 20:
        num_of_columns_new = len(config.driver.find_elements_by_xpath("//div[text() = 'Fields']/../div[5]/div/div[*]"))
        if num_of_columns_new == num_of_columns + 1:
            break
    if num_of_columns == num_of_columns_new:
        raise selenium.common.exceptions.TimeoutException
    elif num_of_columns_new != num_of_columns + 1:
        raise Exception("Can not add a column")
    # click on last field name
    # @class may be 'ui selection dropdown' or 'ui selection upward dropdown'
    config.driver.find_elements_by_xpath("//div[starts-with(@class, 'ui selection ') and contains(@class, 'dropdown')]")[-1].click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'visible menu transition']//span[text() = '" + column_name + "']"))).click()


def delete_last_lexical_property_column():
    num_of_columns = len(config.driver.find_elements_by_xpath("//div[text() = 'Fields']/../div[5]/div/div[*]"))
    elements = config.driver.find_elements_by_xpath("//button[@class = 'ui icon negative button']")
    if not elements:
        return
    elements[-1].click()
    start = time.time()
    while time.time() - start < 20:
        num_of_columns_new = len(config.driver.find_elements_by_xpath("//div[text() = 'Fields']/../div[5]/div/div[*]"))
        if num_of_columns_new == num_of_columns - 1:
            return
    print("Can not delete a column!")


def test_lexical_properties():
    # https://github.com/ispras/lingvodoc-react/issues/249
    logout()
    login(admin, password)
    dictionary = u'Конкорданс Жития св. Феодора на вотском языке елабужского наречия (1913)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Lexical Entries')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(),\"'Lexical Entries' properties...\")]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), \"Lexical Entries' properties\")]/../div[*]/"
                                                                                       "div[text()='Translations']/../"
                                                                                       "div[text()='Fields']")))
    time.sleep(5) # do not delete; needed for Close button
    config.driver.find_element_by_xpath("//button[text() = 'Close']").click()


def test_perspective_properties_has_linked_field_error():
    # https://github.com/ispras/lingvodoc-react/issues/254
    dictionary = 'A 110-Swadesh list for the Nurlat variety of Chuvash (Anatri dialect)'
    open_initial_page()
    open_lexical_properties(dictionary, table_is_empty=True)
    add_lexical_property_column('Sound')
    add_lexical_property_column('Markup')
    # enable 'has linked field' if it is not pressed
    if not config.driver.find_elements_by_xpath("//div[@class = 'ui checked checkbox']"):
        WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Sound']/../..//label[text() = 'has linked field']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Sound']/../../div[3]"))).click()
    time.sleep(5) # don't delete it because items in the drop down list take a long time to load
    # class may be 'ui active visible selection dropdown' or 'ui active visible selection upward dropdown'
    elements = config.driver.find_elements_by_xpath("//div[starts-with(@class, 'ui active visible selection ')]//span[text() = 'Markup']")
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Sound']/../../div[3]"))).click()
    # At the moment, the drop-down list for some reason may contain elements with the same names,
    # so we iterate over all the menu items named 'Markup'
    for element in elements:
        WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Sound']/../../div[3]"))).click()
        WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[starts-with(@class, 'ui active visible selection ')]")))
        element.click()
        # check that no errors appear
        assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=5, assert_msg="Error message found!")
    # Restore to the original state
    delete_last_lexical_property_column()
    delete_last_lexical_property_column()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Close']"))).click()

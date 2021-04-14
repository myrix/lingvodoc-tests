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


# unique new dictionary name
new_dictionary = generate_unique_name()


def test_convert_to_dictionary():
    # https://github.com/ispras/lingvodoc-react/issues/214
    logout()
    login(admin, password)
    config.driver.get(server_url + "/dictionary/2866/5/perspective/2866/9/view")
    time.sleep(2)
    # wait for a table appearance
    waitForXpath("//th[contains(@class, 'entityHeader')]", 50)
    waitForXpath("//div/a[contains(text(),'View published')]", 50).click()

    waitForXpath("//i[@class = 'table icon']").click()
    waitForXpath("//div[text() = 'literary translation']", 15)
    waitForXpath("//button[text() = 'Convert to dictionary...']", 15).click()
    waitForXpath("//button[@class = 'rst__collapseButton']", 15)
    waitForXpath("//button[text() = 'Add']", 15).click()

    elt = waitForXpath("//div/input[@type = 'text']", 15)
    elt.clear()
    elt.send_keys(new_dictionary)
    waitForXpath("//button[text() = 'Select']", 15).click()
    waitForXpath("//button[text() = 'Convert']", 15).click()
    time.sleep(1) #do not remove
    waitForXpath("//button[text() = 'Close']", 15).click()
    # check tasks
    WebDriverWait(config.driver, 15).until(EC.presence_of_element_located((By.XPATH, "//div[text() = '" + new_dictionary + "']")))
    # waiting while the dictionary is being converted
    WebDriverWait(config.driver, 180).until(EC.presence_of_element_located((By.XPATH, "//div[text() = '" + new_dictionary + "']/..//div[@class = 'progress' and text() = '100%']")))


def test_not_empty_word_and_transcription():
    # https://github.com/ispras/lingvodoc-react/issues/258
    # this test must be after adding a new dictionary: test_convert_to_dictionary()
    open_initial_page()

    open_lexical_view(new_dictionary)
    waitForXpath("//table[contains(@class, 'table')]/thead/tr/th[contains(@class, 'entityHeader')]", 20)
    waitForXpath("//a[starts-with(., 'Edit (')]", 15).click()
    # Waiting for the page to load
    waitForXpath("//tbody/tr[*]", 15)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[1]/td[2]/ul/li[*]")),
                                          "The first row of the table contains an empty <Word> field!")
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[1]/td[3]/ul/li[*]")),
                                          "The first row of the table contains an empty <Phonemic transcription> field!")


def test_remove_dictionary():
    # https://github.com/ispras/lingvodoc-react/issues/217
    open_initial_page()
    click_menu('Dashboard')
    waitForXpath("//div[@class = 'img-block']//p[text() = 'Dictionaries']/../a").click()
    config.driver.find_element_by_xpath("//div[@class='ui pointing dropdown link item']/div[text() = '" + new_dictionary + "']").click()
    waitForXpath("//div[text() = '" + new_dictionary + "']/..//span[text() = 'Remove dictionary']", 15).click()
    WebDriverWait(config.driver, 5).until(EC.invisibility_of_element_located((By.XPATH, "//div[@class='ui pointing dropdown link item']/div[text() = '" + new_dictionary + "']")))
    # check that there is no error
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=5)

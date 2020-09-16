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
    dictionary = u'Святой Феодорлэн улэмез = Житие св. Феодора. На вотском языке елабужского наречия (1913)'

    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(),'" + dictionary + "')]/..//div[text()='View (1)']"))).click()
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(),'" + dictionary + u"')]/..//a[text()='Глоссированный текст']"))).click()
    # wait for a table appearance
    WebDriverWait(config.driver, 50).until(EC.visibility_of_element_located((By.XPATH, "//th[contains(@class, 'entityHeader')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[contains(text(),'View published')]"))).click()

    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[@class = 'table icon']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'literary translation']")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Convert to dictionary...']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[@class = 'rst__collapseButton']")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add']"))).click()

    elt = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div/input[@type = 'text']")))
    elt.clear()
    elt.send_keys(new_dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Select']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Convert']"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Close']"))).click()
    # check tasks
    WebDriverWait(config.driver, 15).until(EC.presence_of_element_located((By.XPATH, "//div[text() = '" + new_dictionary + "']")))
    # waiting while the dictionary is being converted
    WebDriverWait(config.driver, 180).until(EC.presence_of_element_located((By.XPATH, "//div[text() = '" + new_dictionary + "']/..//div[@class = 'progress' and text() = '100%']")))


def test_not_empty_word_and_transcription():
    # https://github.com/ispras/lingvodoc-react/issues/258
    # this test must be after adding a new dictionary: test_convert_to_dictionary()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Lingvodoc 3.0']"))).click()
    time.sleep(1)

    # Now there is a bug in lingvo-doc - page needs updating; After this is fixed you need to remove these line
    config.driver.refresh()

    open_lexical_view(new_dictionary)
    WebDriverWait(config.driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//table[contains(@class, 'table')]/thead/tr/th[contains(@class, 'entityHeader')]")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[starts-with(., 'Edit (')]"))).click()
    # Waiting for the page to load
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[*]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[1]/td[2]/ul/li[*]")),
                                          "The first row of the table contains an empty <Word> field!")
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[1]/td[3]/ul/li[*]")),
                                          "The first row of the table contains an empty <Phonemic transcription> field!")


def test_remove_dictionary():
    # https://github.com/ispras/lingvodoc-react/issues/217

    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Dashboard']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[text() = 'Dictionaries']"))).click()
    config.driver.find_element_by_xpath("//div[@class='ui pointing dropdown link item']/div[text() = '" + new_dictionary + "']").click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = '" + new_dictionary + "']/..//span[text() = 'Remove dictionary']"))).click()
    WebDriverWait(config.driver, 5).until(EC.invisibility_of_element_located((By.XPATH, "//div[@class='ui pointing dropdown link item']/div[text() = '" + new_dictionary + "']")))
    # check that there is no error
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=5)

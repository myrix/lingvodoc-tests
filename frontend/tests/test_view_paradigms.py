#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from nose.tools import *
sys.path.append('./config')
import config
from config import *


def add_paradigm_lexical_entry(transcription):
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Add lexical entry']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//tr[count(./td/ul/li)=4]/td[3]//button"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//table//input[@type = 'text']"))).send_keys(transcription)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//table//button/i[@class = 'save icon']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//table//td/ul/li//*[text() = '" + transcription + "']")))


#logout
def test_view_paradigms():
    logout()
    open_lang_db_dictionaries()
    #verify list of dictionaries
    dict_to_verify = u'Materials of P. S. Pallas on dialects of the Ostyak (Ket) language: Yenisei district'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div/div[text()='View (2)']")))
    #click view ->Paradigms
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div/div[text()='View (2)']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Paradigms']")))

    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Paradigms']"))).click()
    #TBD: add verification points


def test_paradigms_view_order():
    # https://github.com/ispras/lingvodoc-react/issues/256
    # checks that paradigms view of a given lexical entry are displayed in the order they were created in the paradigms perspective
    open_initial_page()
    login(admin, password)
    open_lang_db_dictionaries()
    dictionary = 'Dictionary of Yukonda dialect of Mansi'
    open_paradigms(dictionary)

    WebDriverWait(config.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//a[starts-with(., 'Edit (')]"))).click()
    # paradigms to be added
    postfix = str(time.time())
    paradigms = ['first'  + postfix,
                 'second' + postfix,
                 'third'  + postfix]
    for paradigm in paradigms:
        add_paradigm_lexical_entry(paradigm)

    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Paradigms']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Lexical Entries']"))).click()

    word = u'армия'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//input[@class = 'white']"))).send_keys(word, Keys.ENTER)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = '" + word + "']/../../../..//button[starts-with(text(), 'Paradigm and contexts  (')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[text() = 'Add link']"))).click()

    # connect paradigms in another order
    for paradigm in [paradigms[1], paradigms[2], paradigms[0]]:
        elt = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui action input']/input")))
        elt.clear()
        elt.send_keys(paradigm)
        WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//input//following-sibling::button[@class = 'ui icon button']"))).click()
        WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[. = 'Paradigms: 1 result(s)']"))).click()
        WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Connect']"))).click()
        WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Paradigms']/following-sibling::div[2]//button[text() = 'Cancel']"))).click()

    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Cancel']"))).click()
    # for now it is like a bug in lingvo-doc - needs to reload page
    config.driver.refresh()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = '" + word + "']/../../../..//button[starts-with(text(), 'Paradigm and contexts  (')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[starts-with(., 'Paradigms: ')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Paradigms']")))
    elements = config.driver.find_elements_by_xpath("//div[text() = 'Paradigms']/following-sibling::div[1]//table//tr/td[2]/ul/li")
    # paradigms must be displayed in the creation order
    for i, paradigm in enumerate(paradigms[::-1]):
        assert_equal(elements[-i-1].text, paradigm)

    # Test ended; now restore to the original state
    # click 'Remove' for added paradigms
    for i in range(1, 4):
        config.driver.find_elements_by_xpath("//div[text() = 'Paradigms']/following-sibling::div[1]//button[text() = 'Remove']")[-i].click()

    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Paradigms']/following-sibling::div[2]//button[text() = 'Cancel']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Cancel']"))).click()
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'section']//div[text() = 'Lexical Entries']")))
    scroll_to(element)
    config.driver.execute_script("window.scrollTo(0, 0)")
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'section']//div[text() = 'Lexical Entries']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Paradigms']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/label[text() = 'Paradigmatic forms and contexts']")))

    search = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//input[@class = 'white']")))
    # somehow search.clear() does not work
    search.send_keys(Keys.CONTROL, 'a')
    search.send_keys(postfix, Keys.ENTER)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//tbody[count(./tr) = 3]")))

    for elt in config.driver.find_elements_by_xpath("//tbody/tr/td[1]/div"):
        elt.click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Remove lexical entries']"))).click()
    # //tbody[count(./tr) = 0] does not work somehow
    WebDriverWait(config.driver, 20).until(EC.invisibility_of_element_located((By.XPATH, "//tbody/tr")))

    search.send_keys(Keys.CONTROL, 'a')
    search.send_keys(Keys.DELETE, Keys.ENTER)


#TBD: add more tests 


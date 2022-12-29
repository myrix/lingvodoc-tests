#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

from nose.tools import *
sys.path.append('./config')
import config
from config import *


def add_paradigm_lexical_entry(transcription):
    waitForXpath("//button[text() = 'Add lexical entry']", 25).click()
    waitForXpath("//tr[count(./td/ul/li)=4]/td[3]//button", 20).click()
    waitForXpath("//table//input[@type = 'text']", 15).send_keys(transcription)
    waitForXpath("//table//button/i[contains(@class, 'lingvo-icon_save2')]", 15).click()
    waitForXpath("//table//td/ul/li//*[text() = '" + transcription + "']", 15)


#logout
def test_view_paradigms():
    logout()
    open_lang_db_dictionaries()
    waitForXpath("//div/a[contains(@class, 'item') and contains(text(), 'Dictionaries')]", 10).click()
    #verify list of dictionaries
    dict_to_verify = 'Materials of P. S. Pallas on dialects of the Ostyak (Ket) language: Yenisei district'
    waitForXpath("//li/div/span[contains(text(),'" + dict_to_verify + "')]", 25)
    #click view ->Paradigms
    waitForXpath("//li/div/span[contains(text(),'" + dict_to_verify + "')]", 15).click()
    waitForXpath("//li/div/span[contains(text(),'" + dict_to_verify + "')]/..//div//a[text() = 'Paradigms']", 15)

    waitForXpath("//li/div/span[contains(text(),'" + dict_to_verify + "')]/..//div//a[text() = 'Paradigms']", 15).click()
    #TBD: add verification points


def test_paradigms_view_order():
    # https://github.com/ispras/lingvodoc-react/issues/256
    # checks that paradigms view of a given lexical entry are displayed in the order they were created in the paradigms perspective
    open_initial_page()
    login(admin, password)
    open_lang_db_dictionaries()
    waitForXpath("//div/a[contains(@class, 'item') and contains(text(), 'Dictionaries')]", 10).click()
    dictionary = 'Dictionary of Yukonda dialect of Mansi'
    open_paradigms(dictionary)
    #verify page is opened
    waitForXpath("//table[@class = 'ui celled padded table content lingvo-perspective-table']//th//li/label[text() = 'Paradigmatic forms and contexts']", 25)

    waitForXpath("//a[starts-with(., 'Edit (')]", 30).click()
    # paradigms to be added
    postfix = str(time.time())
    paradigms = ['first'  + postfix,
                 'second' + postfix,
                 'third'  + postfix]
    for paradigm in paradigms:
        add_paradigm_lexical_entry(paradigm)

    waitForXpath("//div[text() = 'Paradigms']").click()
    waitForXpath("//span[text() = 'Lexical Entries']").click()

    word = 'армия'
    waitForXpath("//input[@class = 'white']").send_keys(word, Keys.ENTER)
    waitForXpath("//div/span[text() = '" + word + "']/../../../../..//button[starts-with(text(), 'Paradigm and contexts  (')]", 60).click()
    waitForXpath("//a[text() = 'Add link']", 15).click()

    # connect paradigms in another order
    for paradigm in [paradigms[1], paradigms[2], paradigms[0]]:
        elt = waitForXpath("//div[contains(@class, 'ui action input')]/input", 15)
        elt.clear()
        elt.send_keys(paradigm)
        waitForXpath("//input//following-sibling::button[@class = 'ui icon button']", 15).click()
        waitForXpath("//a[. = 'Paradigms: 1 result(s)']", 15).click()
        waitForXpath("//button[text() = 'Connect']", 15).click()
        waitForXpath("//div[text() = 'Paradigms']/following-sibling::div[2]//button[text() = 'Cancel']", 15).click()

    waitForXpath("//button[text() = 'Cancel']", 15).click()
    # for now it is like a bug in lingvo-doc - needs to reload page
    config.driver.refresh()
    waitForXpath("//div/span[text() = '" + word + "']/../../../../..//button[starts-with(text(), 'Paradigm and contexts  (')]", 20).click()
    waitForXpath("//a[starts-with(., 'Paradigms: ')]", 15).click()
    waitForXpath("//div[text() = 'Paradigms']", 15)
    elements = get_elements("//div[text() = 'Paradigms']/following-sibling::div[1]//table//tr/td[2]/ul/li")
    # paradigms must be displayed in the creation order
    for i, paradigm in enumerate(paradigms[::-1]):
        assert_equal(elements[-i-1].text, paradigm)

    # Test ended; now restore to the original state
    # click 'Remove' for added paradigms
    for i in range(1, 4):
        get_elements("//div[text() = 'Paradigms']/following-sibling::div[1]//button[text() = 'Remove']")[-i].click()

    waitForXpath("//div[text() = 'Paradigms']/following-sibling::div[2]//button[text() = 'Cancel']", 15).click()
    waitForXpath("//button[text() = 'Cancel']", 15).click()
    element = waitForXpath("//div[@class = 'section']//div[text() = 'Lexical Entries']")
    scroll_to(element)
    config.driver.execute_script("window.scrollTo(0, 0)")
    waitForXpath("//div[@class = 'section']//div[text() = 'Lexical Entries']").click()
    waitForXpath("//span[text() = 'Paradigms']").click()
    waitForXpath("//li/label[text() = 'Paradigmatic forms and contexts']", 60)

    search = waitForXpath("//input[@class = 'white']")
    # somehow search.clear() does not work
    search.send_keys(Keys.CONTROL, 'a')
    search.send_keys(postfix, Keys.ENTER)
    waitForXpath("//tbody[count(./tr) = 3]", 15)

    for elt in get_elements("//tbody/tr/td[1]/div"):
        elt.click()
    waitForXpath("//button[text() = 'Remove lexical entries']").click()
    # //tbody[count(./tr) = 0] does not work somehow
    WebDriverWait(config.driver, 20).until(EC.invisibility_of_element_located((By.XPATH, "//tbody/tr")))

    search.send_keys(Keys.CONTROL, 'a')
    search.send_keys(Keys.DELETE, Keys.ENTER)


#TBD: add more tests 

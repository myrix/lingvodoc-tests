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


def test_open_lexical():
    open_lang_db_dictionaries()
    #verify list of dictionaries
    dict_to_verify = u'Dictionary of Forest dialect of Enets language (1970)'
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div/div[text()='View (2)']")))
    #click view ->Lexical Entries
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div/div[text()='View (2)']"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Lexical Entries']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Paradigms']")))

    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dict_to_verify + "')]/..//div//div//a[text() = 'Lexical Entries']"))).click()
    #TBD: add verification points
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/div[text() = 'Lexical Entries']")))
    time.sleep(2) #do not remove
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[@class = 'active item' and contains(text(),'View published') and position() = 3]")))
    assert_equal('View published (74)', element.text)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[@class = 'item' and contains(text(),'View contributions') and position() = 4]")))
    assert_equal('View contributions (7)', element.text)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[@class = 'item' and contains(text(),'Merge suggestions') and position() = 5]")))
    assert_equal('Merge suggestions', element.text)

def test_lexical_header():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Phonemic  transcription')]")))
    #TBD: add more verification points

def test_lexical_body():
    text_to_verify = u'piiʔɛza, piis- AOR.3SG.SOsg piiʔɛ-za'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[8]/td[1]/ul/li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'maxa [maxa]'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[3]/td[2]/ul/li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'бояться (он его боится)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[8]/td[3]/ul/li[text() = '" + text_to_verify + "']")))
    #TBD: add more verification points

def test_order_meaning_01():
    #390
    #initial sorted by meaning column asc
    text_to_verify = u'бояться (он его боится)'
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[8]/td[3]/ul/li[text() = '" + text_to_verify + "']")))
    #click on direction asc button to turn off sorting - unsorted
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//th//li[contains(text(),'Meaning')]/span/i[1]"))).click()
    text_to_verify = u'мы двое'
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[8]/td[3]/ul/li[text() = '" + text_to_verify + "']")))
    #click on direction asc button to turn on sorting
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//th//li[contains(text(),'Meaning')]/span/i[1]"))).click()
    text_to_verify = u'бояться (он его боится)'
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[8]/td[3]/ul/li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'бояться (я боюсь)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[9]/td[3]/ul/li[text() = '" + text_to_verify + "']")))

def test_order_meaning_02():
    #390 
    #click on desc direction icon in Meaning column header to turn sorting on
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//th//li[contains(text(),'Meaning')]/span/i[2]"))).click()
    text_to_verify = u'шест на чуму бывает (0,43)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[1]/td[3]/ul/li[text() = '" + text_to_verify + "']")))
    text_to_verify = u'чумовище (0,20 двойной)'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[2]/td[3]/ul/li[text() = '" + text_to_verify + "']")))
    #click on desc direction icon in Meaning column header to turn sorting off - Meaning is unsorted
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//th//li[contains(text(),'Meaning')]/span/i[2]"))).click()
    text_to_verify = u'мы двое'
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//tbody/tr[8]/td[3]/ul/li[text() = '" + text_to_verify + "']")))


def test_cognates_add_connection_default_search_01():
    # https://github.com/ispras/lingvodoc-react/issues/248
    open_initial_page()
    dictionary = u'Dictionary of the Written Record “God’s Law: Picture Book for Young Children. In the Votyak Language of the Glazov Dialect”, (1912)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'ui tabular menu')]/a[contains(text(),'Edit')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text()=\"Cognates\"]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text()='Grouping tag']")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[text()='Add connection']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class,'search icon')]"))).click()
    check_text_of_element(xpath="//a[starts-with(text(),'Paradigms')]",
                          timeout=15,
                          regex='Paradigms: ((\d)+ result\(s\))?$',
                          assert_msg='Can not find string like "Paradigms: 5 result(s)"')
    # close window
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class,'close icon')]"))).click()


#logout
def test_unauth_open_lexical():
    logout()
    dictionary = u'Dictionary of Forest dialect of Enets language (1970)'
    open_lexical_view(dictionary)

def test_unauth_lexical_header():
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Word')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li[contains(text(),'Phonemic  transcription')]")))
    #TBD: add more verification points
    #create def test_unauth_lexical_body()
    #verify that data is the same.

def test_unauth_open_tabs():
    #verify that edit, published menus are not available if user is not logged in
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div/a[@class = 'active item' and contains(text(),'View published') and position() = 1]")))
    assert_equal('View published (74)', element.text)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[@class = 'item' and contains(text(),'View contributions') and position() = 2]")))
    assert_equal('View contributions (7)', element.text)
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div/a[@class = 'item' and contains(text(),'Merge suggestions') and position() = 3]")))
    assert_equal('Merge suggestions', element.text)

def test_unauth_lexical_entries_cmds():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'Lexical Entries')]"))).click()
    time.sleep(1)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'Lexical Entries')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'Lexical Entries')]/..//div[contains(@class,'menu transition visible')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(@class,'menu transition visible')]/a/span[contains(text(),'Paradigms')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(@class,'menu transition visible')]/div[2]/span[contains(text(),'statistics...')]")))
    #TBD: add more verification points


# logged in as administrator
def test_cognates_button():
    # https://github.com/ispras/lingvodoc-react/issues/246
    xpath = "//a[starts-with(text(),'Lexical Entries')]"
    timeout = 15
    regex = "Lexical Entries: (\d)+ result\(s\)$"
    assert_msg = 'Can not find string like "Lexical Entries: 3 result(s)"'

    login(admin, password)
    open_initial_page()
    dictionary = 'Dictionary of the Middle-Cheptsa Dialect of the Northern Dialect of the Udmurt Language (Village Kabakovo, Glazov District)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'ui tabular menu')]/a[contains(text(),'Edit')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Cognates']"))).click()
    check_text_of_element(xpath=xpath,
                          timeout=timeout,
                          regex=regex,
                          assert_msg=assert_msg)

    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Cancel']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Cognates']"))).click()
    check_text_of_element(xpath=xpath,
                          timeout=timeout,
                          regex=regex,
                          assert_msg=assert_msg)

    WebDriverWait(config.driver, timeout).until(EC.visibility_of_element_located((By.XPATH, xpath))).click()
    wait_for_successful_click("//body[*]/div[3]/div[*]/div[*]/button[text() = 'Cancel']", 15)
    check_text_of_element(xpath=xpath,
                          timeout=timeout,
                          regex=regex,
                          assert_msg=assert_msg)
    # close window
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class,'close icon')]"))).click()


def test_search_and_cognates_button():
    # https://github.com/ispras/lingvodoc-react/issues/247
    open_initial_page()
    dictionary = 'Dictionary of the Middle-Cheptsa Dialect of the Northern Dialect of the Udmurt Language (Village Kabakovo, Glazov District)'
    open_lexical_view(dictionary)
    wait_for_successful_click("//div[contains(@class,'ui tabular menu')]/a[contains(text(), 'Edit')]", 15)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Cognates']")))
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@class, 'white')]")))
    input_text = "perV"
    element.send_keys(input_text)
    WebDriverWait(config.driver, 50).until(EC.visibility_of_element_located((By.XPATH, "//button[contains(@type, 'submit')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Cognates']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[text() = 'Add connection']"))).click()
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder = 'Type to search']")))
    element.clear()
    element.send_keys(input_text)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'search icon')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[starts-with(text(), 'Lexical Entries')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//tbody[*]/tr[1]/td[*]/button[text() = 'Connect']"))).click()
    WebDriverWait(config.driver, 15).until(    EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Connected']")))
    WebDriverWait(config.driver, 15).until_not(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Connected']")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//table[contains(@class, 'ui celled padded table')]")))

    # return to the original state
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH,  "//body[*]/div[3]/div[*]/div[*]/button[text() = 'Cancel']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH,  "//a[text() = 'View']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Disconnect']"))).click()
    WebDriverWait(config.driver, 15).until(    EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Disconnected']")))
    WebDriverWait(config.driver, 15).until_not(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Disconnected']")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Cancel']"))).click()
    # clear search
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@class, 'white')]")))
    element.clear()
    element.send_keys(Keys.ENTER)


def test_cognates_add_connection_default_search_02():
    # https://github.com/ispras/lingvodoc-react/issues/250
    open_initial_page()
    dictionary = 'Dictionary of the Middle-Cheptsa Dialect of the Northern Dialect of the Udmurt Language (Village Kabakovo, Glazov District)'
    open_lexical_view(dictionary)
    config.driver.find_element_by_xpath("//a[starts-with(., 'Edit (')]").click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Cognates']")))
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@class,'white')]")))
    element.clear()
    element.send_keys("perV")
    WebDriverWait(config.driver, 50).until(EC.visibility_of_element_located((By.XPATH, "//button[contains(@type,'submit')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Cognates']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[text()='Add connection']"))).click()
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Type to search']")))
    assert_equal(element.get_attribute('value'), "*perV")

    # close window
    config.driver.find_element_by_xpath("//button[text()='Cancel']").click()
    # clear search
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@class,'white')]")))
    element.clear()
    element.send_keys(Keys.ENTER)


def test_cognates_add_connection_search_performance():
    # https://github.com/ispras/lingvodoc-react/issues/245
    timeout = 10
    open_initial_page()
    dictionary = 'Dictionary of the Middle-Cheptsa Dialect of the Northern Dialect of the Udmurt Language (Village Kabakovo, Glazov District)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'ui tabular menu')]/a[contains(text(),'Edit')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Cognates']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[text()='Add connection']"))).click()
    element = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder = 'Type to search']")))
    element.send_keys(Keys.CONTROL + 'a')
    element.send_keys("per")
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder = 'Type to search']/../button[*]"))).click()
    WebDriverWait(config.driver, timeout).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'rst__tree')]")))
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Cancel']"))).click()

def test_hidden_perspective_access():
    #https://github.com/ispras/lingvodoc-react/issues/389
    config.driver.get("http://83.149.198.62/dictionary/1574/274855/perspective/1574/274858/view")
    time.sleep(5) #do not remove
    #verify that admin has access to the perspective
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Tools')]")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[contains(text(),'View published')]")))

def test_hidden_perspective_no_access():
    #https://github.com/ispras/lingvodoc-react/issues/389
    logout()
    login(username, password)
    config.driver.get("http://83.149.198.62/dictionary/1574/274855/perspective/1574/274858/view")
    time.sleep(5) #do not remove
    #verify that julianor does not have access to the perspective 
    text_to_verify_01 = 'Perspective is hidden and you'
    text_to_verify_02 = 't have permissions to access it.'
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'" + text_to_verify_01 + "')]")))
    WebDriverWait(config.driver, 2).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'" + text_to_verify_02 + "')]")))
#login and verify Edit, Publish menus
#TBD: add more tests
#order
#filter
#pages
#Lexical Entries -> commands ('Lexical Entries' roles... etc)
#Tests for Edit etc tabs
#Add lexical entry
#Remove Lexical entry
#Merge Lexical entries

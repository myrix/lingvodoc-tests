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

def test_lexical_roles():
    logout()
    login(admin, password)
    dictionary = u'Dictionary of Forest dialect of Enets language (1970)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'Lexical Entries')]"))).click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(text(),'Lexical Entries')]/..//div[contains(@class,'menu transition visible')]")))
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2//div[contains(@class,'menu transition visible')]/div[2]/span[contains(text(),'roles...')]")))
    element.click()
    header_text = u'\'Lexical Entries\' roles'
    text_value = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'roles')]"))).text
    assert_equal(header_text, text_value)
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/table//th[text() = 'Role']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/table//td[text() = 'Can delete perspective']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/table//td[text() = 'Can edit perspective status']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//button[text() = 'Add']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//button[@title = 'Remove user']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]/div/i[contains(@class,'close icon')]")))

def test_remove_user():
    #verify that the user is in the table 
    user = u'Норманская Юлия Викторовна'
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/table//th[2][text() = '" + user + "']")))
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//button[@title = 'Remove user']"))).click()
    time.sleep(3) #do not remove
    assert_equal(len(config.driver.find_elements_by_xpath("//div[contains(@class,'visible active')]//button[@title = 'Remove user']")), 0, "Remove user button should not be found")
    assert_equal(len(config.driver.find_elements_by_xpath("//div[contains(@class,'visible active')]//div/table//th[2][text() = '" + user + "']")), 0, "This column should not be in the table")

def test_add_user():
    user_to_add = u'Норманская Юлия Викторовна'
    element = WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//input[contains(@class,'search')]")))
    element.clear()
    element.send_keys(user_to_add)
    element.send_keys(Keys.RETURN)
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//button[text() = 'Add']"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div/table//th[2][text() = '" + user_to_add + "']")))
    assert_equal(len(config.driver.find_elements_by_xpath("//div[contains(@class,'visible active')]//button[@title = 'Remove user']")), 1, "Remove user button should be found")

def test_lexical_close_roles():
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = 'Close']"))).click()


def test_lexical_roles_user_not_logged_in():
    # https://github.com/ispras/lingvodoc-react/issues/151
    logout()
    dictionary = 'Dictionary of the dialect of vil. Alkino (Ishbuldina Aliya ishmuratovna, born in 1958) Salavatsky district, Bashkortostan'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Lexical Entries')]"))).click()
    # if user not signed in
    # then "'Lexical Entries' roles..." menu should be not available
    WebDriverWait(config.driver, 10).until_not(EC.visibility_of_element_located((By.XPATH, "//span[text()=\"'Lexical Entries' roles...\"]")))


def test_lexical_roles_user_logged_as_non_admin():
    # https://github.com/ispras/lingvodoc-react/issues/151
    login(username, password)
    open_initial_page()
    dictionary = 'Dictionary of the dialect of vil. Alkino (Ishbuldina Aliya ishmuratovna, born in 1958) Salavatsky district, Bashkortostan'
    open_lexical_view(dictionary)
    element = WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'dropdown')]//div[text() = 'Lexical Entries']")))
    scroll_to(element)
    time.sleep(1) # do not remove
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'dropdown')]//div[text() = 'Lexical Entries']"))).click()
    WebDriverWait(config.driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//span[text()=\"'Lexical Entries' roles...\"]"))).click()
    # message like "GraphQL error: Client 3069 doesn't have 'view' permissions for 'perspective_role' [2774, 35]."
    # should appear
    check_text_of_element(xpath="//div[starts-with(@class,'ui red message')]",
                          timeout=10,
                          regex=".*doesn't.*have.*permissions.*role",
                          assert_msg='a pop-up message should appear')

#TBD:
#modify options
#add user
#delete user
#close dialog
#add more verification points
#logout and open role dialog twice



 

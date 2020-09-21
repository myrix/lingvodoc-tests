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


def merge_first_unmerged_group():
    # searches for the first group that has a 'Merge group' button
    # and merges all the elements in it

    MAX_GROUPS_ON_PAGE = 10
    button_found = False

    # search first available group with "Merge group" button
    for i in range(2, MAX_GROUPS_ON_PAGE + 2):
        try:
            config.driver.find_element_by_xpath("//div[@class='ui segment']/div[" + str(i) +"]/div[3]/div/button[text()='Merge group']")
        except Exception as exc:
            pass
        else:
            button_found = True
            break
    if not button_found:
        assert False, "Cannot find group to merge"
    # when you click on the checkbox for an entire group,
    # for some reason all the elements from this group are not always selected,
    # sometimes more elements are added to this group and you need to click on this checkbox several times
    MAX_CLICKS_ON_CHECKBOX = 100
    # MAX_CLICKS_ON_CHECKBOX is the maximum number of clicks to select all items from this group
    xpath = "//div[@class='ui segment']/div[" + str(i) +"]//thead/tr/th[1]/div"
    elt = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, xpath)))
    # click on the checkbox until all items are selected
    for click_num in range(MAX_CLICKS_ON_CHECKBOX):
        wait_for_successful_click(xpath, 10)
        if elt.get_attribute('class') == 'ui checked fitted checkbox':
            break
    if elt.get_attribute('class') != 'ui checked fitted checkbox':
        assert False, "Cannot select all checkboxes in merge group"
    wait_for_successful_click("//div[@class='ui segment']/div[" + str(i) +"]//button[text()='Merge group']", 10)


def test_merge_on_several_pages():
    # https://github.com/ispras/lingvodoc-react/issues/229

    # This test changes the state of the database. After about 10 launches it stops passing
    logout()
    login(admin, password)
    dictionary = u'Dictionary of the Written Record “The Life of St. Theodore: In the Votyak Language of the Elabuga Dialect”  (1913)'
    open_lexical_view(dictionary)
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[text()='Merge suggestions']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'With field selection')]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text()= 'Add field']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Levenshtein')]/../../../div[1]/div[*]"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Word']"))).click()
    elt = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui labeled input']/input")))
    elt.clear()
    elt.send_keys("1.0")

    time.sleep(5) # do not delete
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'View suggestions']"))).click()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[starts-with(text(), 'Group #0, confidence: ')]")))
    merge_first_unmerged_group()
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=10)
    merge_first_unmerged_group()
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=10)
    xpath = "//a[text() = '2']"
    elt = WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, xpath)))
    action = ActionChains(config.driver)
    action.move_to_element(elt)
    wait_for_successful_click(xpath, 10, scroll=False)
    # check that we have successfully switched to the second page
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[starts-with(text(), 'Group #10')]")))
    merge_first_unmerged_group()
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=10)
    merge_first_unmerged_group()
    assert_xpath_found("//div[starts-with(@class,'ui red message')]", timeout=10)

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

#perspective_01 = 'Uralic › Permian › Udmurt › Corpus of Udmurt texts (2021) › Texts'
perspective_01 = 'Uralic › Permian › Komi › Komi-Zyryan › Corpus of Standard Komi › Литературный коми'
word_01 = '1'
#word_02 = 'абдраны'
word_02 = 'гижны'
perspective_02 = 'Uralic › Permian › Udmurt › Corpus test › Test'


#https://github.com/ispras/lingvodoc-react/issues/762 (non-existent verb prefix filter)
#https://github.com/ispras/lingvodoc-react/issues/672
def test_non_existing_verb_prefix():
    open_tools_valency()
    create_valency_data(perspective_01)
    waitForXpath("//label[text()='Sort by verbs']").click()
    time.sleep(1)
    #type '1' in No verbs field
    set_text("//input[@placeholder = 'Verb prefix filter...']", word_01)
    #click Apply filter
    waitForXpath("//button[text() = 'Apply filter (prefix \"" + word_01 + "\")']").click()
    #verify
    waitForXpath("//p[text() = 'No instances.']")
    #TBD: option Sort by verbs OFF #783
    waitForXpath("//label[text()='Sort by verbs']").click()
    time.sleep(1)
    #verify
    text_to_verify = waitForXpath("//p[contains(text(),'Instances')]").text
    assert_in('Instances (1-25', text_to_verify)

# https://github.com/ispras/lingvodoc-react/issues/686
def test_sort_by_verbs_01():
    open_initial_page()
    open_tools_valency()
    create_valency_data(perspective_01)
    waitForXpath("//label[text()='Sort by verbs']").click()
    time.sleep(1)
    # type '1' in No verbs field
    set_text("//input[@placeholder = 'Verb prefix filter...']", word_01)
    # choose another perspective
    create_valency_data(perspective_02, init_text=perspective_01)
    waitForXpath("//label[text()='Sort by verbs']").click()
    # verify that input is not filled and set text
    set_text("//input[@placeholder = 'Verb prefix filter...' and @value= '']", word_01)
    # uncheck and check again 'Sort by verbs'
    waitForXpath("//label[text()='Sort by verbs']").click()
    waitForXpath("//label[text()='Sort by verbs']").click()
    # verify that input is not filled
    waitForXpath("//input[@placeholder = 'Verb prefix filter...' and @value= '']")

# https://github.com/ispras/lingvodoc-react/issues/678
def test_sort_by_verbs_02():
    open_initial_page()
    open_tools_valency()
    create_valency_data(perspective_01)
    instances1 = waitForXpath("//p[starts-with(., 'Instances (1-')]").text
    waitForXpath("//label[text()='Sort by verbs']").click()
    time.sleep(1)
    # type 'абдраны' in No verbs field
    set_text("//input[@placeholder = 'Verb prefix filter...']", word_02)
    waitForXpath(f"//button[text() = 'Apply filter (prefix \"{word_02}\")']").click()
    instances2 = waitForXpath("//p[starts-with(., 'Instances (1-')]", before=1).text
    waitForXpath("//label[text()='Sort by verbs']").click()
    instances3 = waitForXpath("//p[starts-with(., 'Instances (1-')]", before=1).text
    print(instances1)
    print(instances2)
    print(instances3)
    assert_not_equal(instances2, instances3, "The same elements are listed regardless the filter")
    assert_equal(instances1, instances3, "List of instances must be the same before filtering and after the filter is disabled")

#https://github.com/ispras/lingvodoc-react/issues/654
#https://github.com/ispras/lingvodoc-react/issues/674
def test_selected_by_default():
    open_initial_page()
    open_tools_valency()

    create_valency_data(perspective_01)
    waitForXpath("//div[not(contains(@class, 'checked'))]/label[contains(., 'Selected by default:')]", before=1).click()
    waitForXpath("//button[text() = 'Accept all selected' and not(contains(@class, 'disabled'))]").click()
    assert_xpath_absent("//div[starts-with(@class,'ui red message')]", timeout=5)
    waitForXpath("//button[text() = 'Reject all selected' and not(contains(@class, 'disabled'))]").click()
    assert_xpath_absent("//div[starts-with(@class,'ui red message')]", timeout=5)

    create_valency_data(perspective_02, init_text=perspective_01)
    waitForXpath("//div[contains(@class, 'checked')]/label[contains(., 'Selected by default:')]", before=1)
    waitForXpath("//button[text() = 'Accept all selected' and not(contains(@class, 'disabled'))]").click()
    assert_xpath_absent("//div[starts-with(@class,'ui red message')]", timeout=5)
    waitForXpath("//button[text() = 'Reject all selected' and not(contains(@class, 'disabled'))]").click()
    assert_xpath_absent("//div[starts-with(@class,'ui red message')]", timeout=5)

    waitForXpath("//div[contains(@class, 'checked')]/label[contains(., 'Selected by default:')]").click()
    waitForXpath("//button[text() = 'Accept all selected' and contains(@class, 'disabled')]")
    waitForXpath("//button[text() = 'Reject all selected' and contains(@class, 'disabled')]")

#https://github.com/ispras/lingvodoc-react/issues/655
def test_pagination():
    pgn = "//div[contains(@class, 'pagination')]"
    assert len(get_elements(pgn)) == 2, "Two pagination panels are expected"

    first = "//a[text() = '«']"
    prev = "//a[text() = '⟨']"
    next = "//a[text() = '⟩']"
    last = "//a[text() = '»']"
    curr = "//a[contains(@class, 'active')]"
    goto_p = "//span[text() = 'Go to page:']/following-sibling::div/input"
    go_btn = "//span[text() = 'Go to page:']/following-sibling::div[text() = 'Go']"
    itm_pp = "//span[text() = 'Items per page:']/following-sibling::div/div"

    for (button, result) in (next, '2'), (next, '3'), (prev, '2'), (first, '1'):
        get_element(pgn + button).click()
        assert get_element(pgn + curr).text == result, "Not expected page after navigation buttons press"

    get_element(pgn + last).click()
    last_pg = get_element(pgn + curr).text

    for (page, result) in ('0', '1'), ('50', '50'), (str(int(last_pg) + 1), last_pg):
        set_text(goto_p, page)
        get_element(go_btn).click()
        #print(get_element(pgn + curr).text)
        assert get_element(pgn + curr).text == result, "Not expected page after goto"

    set_text(goto_p, '51', enter=True)  #676
    assert get_element(pgn + curr).text == '51', "Not expected page after goto"
    # +/-2 pages can be navigated
    for pg_num in range(49, 54):
        waitForXpath(f"{pgn}//a[text() = '{pg_num}']")

    #TBD: test items per page here

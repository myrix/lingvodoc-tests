#!/usr/bin/env python
# -*- coding: utf-8 -*-

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from nose.tools import *
import sys, time
sys.path.append('./config')
import config
from config import *


def get_dictionary_ids(url):
    # get url like http://83.149.198.62/dictionary/2998/3361/perspective/2998/3362/view
    # return tuple [2998, 3361, 3362]
    # 3361 - looks like dictionary id
    # 3362 - looks like perspective id
    re_match = re.match('.*\/(\d+)\/[^\d]*\/(\d+)\/(\d+)[^\d]*$', url)
    if not re_match:
        return None
    return re_match.group(2), re_match.group(1), re_match.group(3)


def test_undo_remove_perspective():
    try_ (undo_remove_perspective)


def check_entity_absence(entity_url):
    current_url = config.driver.current_url
    config.driver.get(entity_url)
    waitForXpath("//div[text() = 'This entity was deleted']", 20, before=1)
    config.driver.get(current_url)


def undo_remove_perspective():
    # https://github.com/ispras/lingvodoc-react/issues/240
    logout()
    login(admin, password)
    open_dictionaries()
    dictionary = "Dictionary of Central Krasnoslobodskoy dialect of the Moksha language (vil. New Sindorovo recorded from V. I. Grishun'a)"
    els = get_elements("//div[contains(text(), 'Dictionary of')]")
    # for the curl command we need dictionary IDs. They can be taken from the 'Lexical Entries' url
    xpath = "//div[text() = \"" + dictionary + "\"]/../../../..//span[text() = 'Lexical Entries']"
    # find URL of 'Lexical View' for this dictionary
    elt = config.driver.find_element_by_xpath(xpath + "/../following-sibling::div/a[1]")
    url = elt.get_attribute('href')
    id1, _, id2 = get_dictionary_ids(url)
    # removing Lexical Entry
    elt = config.driver.find_element_by_xpath(xpath)
    elt.click()
    waitForXpath("//div[@class = 'menu transition visible']//div[text() = 'Remove perspective']").click()
    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    # wait until Lexical Entry disappear
    WebDriverWait(config.driver, 10).until(EC.invisibility_of_element(elt))

    #verify that the removed perspective is not available by its url
    #https://github.com/ispras/lingvodoc-react/issues/242
    check_entity_absence(url)

    # run curl command
    params = '{"variables":{"id":[%s,%s]},"query":"mutation undelete($id: LingvodocID!) { undelete_perspective(id: $id) { triumph }}"}' % (id1, id2)
    config.app.post('/api/graphql',
                    params=params,
                    content_type='application/json',
                    headers={'Cookie': get_admin_header()})
    config.driver.refresh()
    waitForXpath("//div[text() = \"" + dictionary + "\"]", 15)
    elts = get_elements(xpath)
    # check that deleted Lexical Entries have appeared
    assert_equal(len(elts), 1, 'The deleted perspective did not appear')


def test_undo_remove_dictionary():
    # https://github.com/ispras/lingvodoc-react/issues/240
    time.sleep(1)
    open_initial_page()
    open_dictionaries()
    dictionary = "Dictionary of Central Krasnoslobodskoy dialect of the Moksha language (vil. New Sindorovo recorded from V. I. Grishun'a)"
    # for the curl command we need dictionary IDs. They can be taken from the 'Lexical Entries' url
    xpath_dict = "//div[text() = \"" + dictionary + "\"]"
    # find URL of 'Lexical View' for this dictionary
    elt = get_element(xpath_dict + "/../../../../div[2]/div[1]//i[@class = 'lingvo-icon lingvo-icon_view']/..")
    url = elt.get_attribute('href')
    id1, id2, _ = get_dictionary_ids(url)
    # removing Dictionary
    elt = get_element(xpath_dict)
    elt.click()
    waitForXpath("//div[contains(@class, 'menu transition visible')]//div[text() = 'Remove dictionary']").click()
    #confirm deletion by clicking OK in Confirmation dialog
    click_button_in_dialog("OK")
    # wait until Dictionary disappear
    WebDriverWait(config.driver, 10).until(EC.invisibility_of_element(elt))

    #verify that the removed dictionary is not available by its url
    #https://github.com/ispras/lingvodoc-react/issues/242
    check_entity_absence(url)

    # run curl command
    params = '{"variables":{"id":[%s,%s]},"query":"mutation undelete($id: LingvodocID!) { undelete_dictionary(id: $id) { triumph }}"}' % (id1, id2)
    config.app.post('/api/graphql',
                    params=params,
                    content_type='application/json',
                    headers={'Cookie': get_admin_header()})
    config.driver.refresh()
    # check that deleted dictionary have appeared
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, xpath_dict)), 'The deleted dictionary did not appear')

#https://github.com/ispras/lingvodoc-react/issues/262
def test_sort_dictionary():
    dict_url = "/dictionary/657/3/perspective/657/4/edit"
    th_mask = "//table/thead/tr[1]/th"
    head_xpath = "//label[text() = 'Paradigm and contexts ']/.."
    sort_up = "//i[contains(@class, 'lingvo-icon lingvo-icon_sort_up')]"
    sort_down = "//i[contains(@class, 'lingvo-icon lingvo-icon_sort_down')]"

    #get number of sorting column
    config.driver.get(server_url + dict_url)
    waitForXpath("//div[contains(text(), 'Total items:')]", 30) #wait for table

    col_sum = len(get_elements(th_mask))
    col_num = [i+1 for i in range(col_sum) if get_element(f"{th_mask}[{i+1}]{head_xpath}")][0]
    col_btn = f"//table/tbody/tr/td[{col_num}]//button[contains(@class, 'lingvo-labeled-button')]"

    #sort_up
    waitForXpath(head_xpath + sort_up).click()
    time.sleep(2)
    waitForXpath("//a[@type = 'lastItem']").click()
    waitForXpath("//a[@type = 'prevItem']").click()
    time.sleep(1)
    col_txt = [button.text for button in get_elements(col_btn)]
    assert_equal(col_txt, sorted(col_txt), "Ascending sorting is not correct")

    #sort_down
    waitForXpath(head_xpath + sort_down).click()
    time.sleep(2)
    waitForXpath("//a[@type = 'firstItem']").click()
    time.sleep(1)
    col_txt = [button.text for button in get_elements(col_btn)]
    assert_equal(col_txt, sorted(col_txt, reverse=True), "Descending sorting is not correct")

#https://github.com/ispras/lingvodoc-react/issues/257
def test_click_paradigm_link():
    #after descending sorting
    waitForXpath("//button[contains(@class, 'lingvo-labeled-button') and starts-with(text(), 'Paradigm and contexts  (')]").click()
    waitForXpath("//a[starts-with(text(), 'Paradigms:')]", 20, before=2).click()
    waitForXpath("//div[@class = 'header' and text() = 'Paradigms']")

#https://github.com/ispras/lingvodoc-react/issues/123
def test_dict_menu_overlapping():
    cdriver().get(server_url + '/dictionaries_all')
    waitForXpath("//a[text() = 'Table of contents']", 15)
    waitForXpath("//input[@class = 'search']").send_keys('Ket', Keys.ENTER)
    #reduce window size
    tab = waitForXpath("//div[@class= 'dictionaries-tabs']")
    cdriver().set_window_size(tab.rect['width'], tab.rect['height'])
    #scroll the element close to the window bottom edge and click it
    item = waitForXpath("//li[@class = 'node_dict']", 15)  # the first of found dictionaries
    cdriver().execute_script('return arguments[0].scrollIntoView(false);', item)
    time.sleep(1)
    item.click()
    #check the menu position
    menu = waitForXpath("//div[@class = 'menu transition visible']")
    menu_bottom = menu.rect['y'] + menu.rect['height']
    cdriver().maximize_window()
    assert menu_bottom < tab.rect['height'], "Menu is overlapped by the window edge"

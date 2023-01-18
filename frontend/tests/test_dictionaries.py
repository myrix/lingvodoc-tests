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
    # run curl command
    params = '{"variables":{"id":[%s,%s]},"query":"mutation undelete($id: LingvodocID!) { undelete_dictionary(id: $id) { triumph }}"}' % (id1, id2)
    config.app.post('/api/graphql',
                    params=params,
                    content_type='application/json',
                    headers={'Cookie': get_admin_header()})
    config.driver.refresh()
    # check that deleted dictionary have appeared
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, xpath_dict)), 'The deleted dictionary did not appear')


def test_dic_not_empty():
    # https://github.com/ispras/lingvodoc-react/issues/923
    my_csv = "nsamoyedmerged4.csv"
    column = "SOURCE"
    dictionary_name = "Autotest: 923"

    # upload csv file
    upload_file_in_my_file(my_csv, 'Starling/CSV')

    # import dictionary from my_file
    open_initial_page()
    submenu('Dashboard', 'Import Excel and Starling dictionaries')
    waitForXpath("//div[@class = 'linker']//i[@class = 'dropdown icon']").click()
    waitForXpath(f"//div//span[text() = '{my_csv}']").click()
    waitForXpath(f"//div[@class = 'blob-columns']//button[text() = '{column}']").click()
    # select Keep
    waitForXpath("//div[contains(@class, 'flowing popup')]//*[text() = 'Keep']").click()
    # click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']").click()
    # set Field 'type' to Word
    waitForXpath("//button[text()='Field Type']").click()
    waitForXpath(
        "//div[contains(@class, 'content popup-field-type')]//button[contains(@class, 'button') and text() = 'Word (Text)']").click()
    # click Next Step
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Next Step']").click()
    # select parent language (any)
    waitForXpath("//button[contains(@class, 'button') and text() = 'Select Parent Language']").click()
    waitForXpath("(//button[text()='Select'])[1]", 25).click()
    # type name translation
    waitForXpath("(//div[@class='ui input']//input)[1]").send_keys(dictionary_name)
    # open tasks and clear completed
    click_tasks_button()
    time.sleep(1)  # do not remove
    clear_button = get_element("//button[not(contains(@class, 'disabled')) and text() = 'Clear completed']")
    if clear_button:
        clear_button.click()
    # submit task and verify success
    waitForXpath("//button[contains(@class, 'fluid button') and text() = 'Submit']").click()
    waitForXpath("//div[text() = 'Starling dictionary conversion']/..//div[text() = '(10/10) Finished']", 25)
    waitForXpath("//button[not(contains(@class, 'disabled')) and text() = 'Clear completed']").click()
    time.sleep(2)  # don't remove

    # Check if the dictionary is not empty
    xpath_to_view = \
        f"//div[@class = 'divider text' and text() = '{dictionary_name}']/../../../..//span[text() = 'CSV (Starling) data']/../..//i[contains(@class, 'lingvo-icon_view')]"
    open_initial_page()
    open_dictionaries()
    #in My dictionaries tab
    refreshForXpathAppear(xpath_to_view).click()
    # Verify that the dictionary is not empty
    # here is just <dot> instead of text() because of multiply text nodes
    is_empty = get_element("//a[. = 'Publish (0)']")

    # remove my_file
    open_initial_page()
    open_my_files()
    remove_uploaded_file(my_csv)
    # remove my_dictionary(s)
    delete_dictionary(dictionary_name)

    assert_is_none(is_empty)

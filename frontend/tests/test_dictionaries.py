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


def get_dictionary_ids(url):
    # get url like http://83.149.198.62/dictionary/2998/3361/perspective/2998/3362/view
    # return tuple [2998, 3361, 3362]
    # 3361 - looks like dictionary id
    # 3362 - looks like perspective id, ie id of 'Lexical Entries' or 'Paradigms'
    re_match = re.match('.*\/(\d+)\/[^\d]*\/(\d+)\/(\d+)[^\d]*$', url)
    if not re_match:
        return None
    return re_match.group(2), re_match.group(1), re_match.group(3)


def test_undo_remove_perspective():
    # https://github.com/ispras/lingvodoc-react/issues/240
    logout()
    login(admin, password)
    open_dictionaries()
    dictionary = "Dictionary of Central Krasnoslobodskoy dialect of the Moksha language (vil. New Sindorovo recorded from V. I. Grishun'a)"
    # for the curl command we need dictionary IDs. They can be taken from the 'Lexical Entries' url
    xpath = "//div[text() = \"" + dictionary + "\"]/../../..//div[text() = 'Lexical Entries']"
    elt = config.driver.find_element_by_xpath(xpath + "/../following-sibling::a[1]")
    id1, unused, id2 = get_dictionary_ids(elt.get_attribute('href'))
    # removing Lexical Entry
    elt = config.driver.find_element_by_xpath(xpath)
    elt.click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'menu transition visible']//span[text() = 'Remove perspective']"))).click()
    # wait until Lexical Entry disappear
    WebDriverWait(config.driver, 10).until(EC.invisibility_of_element(elt))
    # for the curl command we need cookies for authentication. Getting these cookies and client_id
    client_id, auth_tkt = get_client_id_and_auth_tkt(admin, password)
    cmd = ['curl',
           server_url + '/api/graphql',
           '-H', "'content-type: application/json'",
           '-H', "'Cookie: locale_id=2; auth_tkt={auth_tkt}; client_id={client_id}'".format(auth_tkt=auth_tkt, client_id=client_id),
           '--data', "'" + '{"variables":{"id":[' + id1 + "," + id2  + ']},"query":"mutation undelete($id: LingvodocID!) { undelete_perspective(id: $id) { triumph }}"}' + "'"
           ]
    # to save the framing by quotes, we glue the list into a line
    cmd = ' '.join(cmd)
    # in Linux quotes should be like this --data-raw '{"variables":{"id":[2998,3362]}}'
    # in Windows :                       --data-raw "{\"variables\":{\"id\":[2998,3362]}}"
    if platform.system() == 'Windows':
        cmd = change_quotas(cmd)
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True)
    p.communicate()
    config.driver.refresh()
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = \"" + dictionary + "\"]")))
    elts = config.driver.find_elements_by_xpath(xpath)
    # check that deleted Lexical Entries have appeared
    assert_equal(len(elts), 1, 'The deleted perspective did not appear')


def test_undo_remove_dictionary():
    # https://github.com/ispras/lingvodoc-react/issues/240
    open_dictionaries()
    dictionary = "Dictionary of Central Krasnoslobodskoy dialect of the Moksha language (vil. New Sindorovo recorded from V. I. Grishun'a)"
    # for the curl command we need dictionary IDs. They can be taken from the 'Lexical Entries' url
    xpath_dict = "//div[text() = \"" + dictionary + "\"]"
    elt = config.driver.find_element_by_xpath(xpath_dict + "/../../..//div[text() = 'Lexical Entries']/../following-sibling::a[1]")
    id1, id2, unused = get_dictionary_ids(elt.get_attribute('href'))
    # removing Dictionary
    elt = config.driver.find_element_by_xpath(xpath_dict)
    elt.click()
    WebDriverWait(config.driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui active visible pointing dropdown link item']/..//span[text() = 'Remove dictionary']"))).click()
    # wait until Dictionary disappear
    WebDriverWait(config.driver, 10).until(EC.invisibility_of_element(elt))
    # for the curl command we need cookies for authentication. Getting these cookies and client_id
    client_id, auth_tkt = get_client_id_and_auth_tkt(admin, password)
    cmd = ['curl',
           server_url + '/api/graphql',
           '-H', "'content-type: application/json'",
           '-H', "'Cookie: locale_id=2; auth_tkt={auth_tkt}; client_id={client_id}'".format(auth_tkt=auth_tkt, client_id=client_id),
           '--data', "'" + '{"variables":{"id":[' + id1 + "," + id2  + ']},"query":"mutation undelete($id: LingvodocID!) { undelete_dictionary(id: $id) { triumph }}"}' + "'"
           ]
    # to save the framing by quotes, we glue the list into a line
    cmd = ' '.join(cmd)
    # in Linux quotes should be like this --data-raw '{"variables":{"id":[2998,3362]}}'
    # in Windows :                       --data-raw "{\"variables\":{\"id\":[2998,3362]}}"
    if platform.system() == 'Windows':
        cmd = change_quotas(cmd)
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True)
    p.communicate()
    config.driver.refresh()
    # check that deleted dictionary have appeared
    WebDriverWait(config.driver, 15).until(EC.visibility_of_element_located((By.XPATH, xpath_dict)), 'The deleted dictionary did not appear')

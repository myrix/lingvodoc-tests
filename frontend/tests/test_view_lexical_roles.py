#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys, time
from selenium.webdriver.common.keys import Keys
from nose.tools import *
sys.path.append('./config')
import config # pylint: disable=unused-import
from config import *

def test_lexical_roles():
    logout()
    login(admin, password)
    dictionary = 'Dictionary of Forest dialect of Enets language (1970)'
    open_lexical_view(dictionary)
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]", 15).click()
    waitForXpath("//h2//div[contains(text(),'Lexical Entries')]/..//div[contains(@class,'menu transition visible')]")
    element = waitForXpath("//h2//div[contains(@class, 'menu transition visible')]//span[text() = 'Roles']")
    element.click()
    header_text = '\'Lexical Entries\' roles'
    text_value = waitForXpath("//div[contains(@class,'visible active')]/div/div[contains(@class,'header') and contains(text(), 'roles')]", 10).text
    assert_equal(header_text, text_value)
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[text() = 'Role']", 10)
    waitForXpath("//div[contains(@class,'visible active')]//div/table//td[text() = 'Can delete perspective']")
    waitForXpath("//div[contains(@class,'visible active')]//div/table//td[text() = 'Can edit perspective status']")
    waitForXpath("//div[contains(@class,'visible active')]//button[text() = 'Add']")
    waitForXpath("//div[contains(@class,'visible active')]//button[@title = 'Remove user']")
    waitForXpath("//div[contains(@class,'visible active')]/div/i[contains(@class,'close icon')]")

def test_remove_user():
    #verify that the user is in the table 
    user = 'Норманская Юлия Викторовна'
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[2][text() = '" + user + "']", 10)
    waitForXpath("//div[contains(@class,'visible active')]//button[@title = 'Remove user']").click()
    time.sleep(3) #do not remove
    assert_equal(len(get_elements("//div[contains(@class,'visible active')]//button[@title = 'Remove user']")), 0, "Remove user button should not be found")
    assert_equal(len(get_elements("//div[contains(@class,'visible active')]//div/table//th[2][text() = '" + user + "']")), 0, "This column should not be in the table")
    ### 207
    select_user = waitForXpath("//div[contains(@class, 'default text') and text() = 'Select user']/preceding-sibling::input")
    assert select_user, "'Select user' text field looks wrong"
    select_user.click()
    select_user.send_keys(Keys.TAB)
    waitForXpath("//div[contains(@class, 'default text') and text() = 'Select user']")
    ###

def test_add_user():
    user_to_add = 'Норманская Юлия Викторовна'
    element = waitForXpath("//div[contains(@class,'visible active')]//input[contains(@class,'search')]")
    element.clear()
    element.send_keys(user_to_add)
    element.send_keys(Keys.RETURN)
    waitForXpath("//div[contains(@class,'visible active')]//button[text() = 'Add' and not(contains(@class, 'disabled'))]").click()
    waitForXpath("//div[contains(@class,'visible active')]//div/table//th[2][text() = '" + user_to_add + "']", 10)
    assert_equal(len(get_elements("//div[contains(@class,'visible active')]//button[@title = 'Remove user']")), 1, "Remove user button should be found")

def test_search_by_login():
    login_to_search = 'irnor' #759
    user_to_search = 'Ирина Норманская (irnor)'
    element = waitForXpath("//div[contains(@class,'visible active')]//input[contains(@class,'search')]")
    element.clear()
    element.send_keys(login_to_search)
    element.send_keys(Keys.RETURN)
    assert_equal(len(get_elements("//div[contains(@class,'visible active')]//input[contains(@class,'search')]/../div[text() = '" + user_to_search + "']")), 1, "Remove user button should be found")

def test_lexical_close_roles():
    click_button_in_dialog('Close')

def test_lexical_roles_user_not_logged_in():
    # https://github.com/ispras/lingvodoc-react/issues/151
    logout()
    dictionary = 'Dictionary of the dialect of vil. Alkino (Ishbuldina Aliya ishmuratovna, born in 1958) Salavatsky district, Bashkortostan'
    open_lexical_view(dictionary)
    waitForXpath("//div[contains(text(),'Lexical Entries')]", 10).click()
    # if user not signed in
    # then "'Lexical Entries' roles..." menu should be not available
    waitForXpathDisappear("//div[contains(@class, 'menu transition visible')]//span[text() = 'Roles']", 10)

def test_lexical_roles_user_logged_as_non_admin():
    # https://github.com/ispras/lingvodoc-react/issues/151
    login(username, password)
    open_initial_page()
    dictionary = 'Dictionary of the dialect of vil. Alkino (Ishbuldina Aliya ishmuratovna, born in 1958) Salavatsky district, Bashkortostan'
    open_lexical_view(dictionary)
    element = waitForXpath("//div[contains(@class,'dropdown')]//div[text() = 'Lexical Entries']", 10)
    scroll_to(element)
    time.sleep(1) # do not remove
    waitForXpath("//div[contains(@class,'dropdown')]//div[text() = 'Lexical Entries']", 10).click()
    waitForXpath("//div[contains(@class, 'menu transition visible')]//span[text() = 'Roles']", 10).click()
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



 

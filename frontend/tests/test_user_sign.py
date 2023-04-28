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
from random import randint

date_stamp = str(datetime.datetime.now())[-4:]
user_login_01 = "autotest_user" + date_stamp
user_fio_01 = "autotest_user_fio" + date_stamp
user_email_01 = user_login_01 + "@ispras.ru"
user_pw_01 = "test"
user_confirm_pw_01 = "test"
file_01 = 'autotest_image.jpg'
user_email_01_incorrect = 'incorrect mail adress'
user_confirm_pw_01_incorrect = 'incorrect pw in confirmation field'

def select_user(search_string):
    search = waitForXpath("//input[@class = 'search']")
    search.send_keys(search_string)
    time.sleep(1)
    waitForXpath("//div[contains(@class, 'search selection dropdown')]//span[contains(text(),'" + user_login_01 + "')]").click()

def enter_bio(login, full_name, email, pwd, confirm_pwd):
    logout()
    waitForXpath("//div[text() = 'Sign Up']", 15).click()
    time.sleep(1) #do not remove
    waitForXpath("//form//button[contains(@class, 'disabled') and text() = 'Submit']")
    #enter data
    set_text("//input[@placeholder='Full name']", full_name)
    set_text("//input[@placeholder='Email']", email)
    set_text("//input[@placeholder='Password']", pwd)
    set_text("//input[@placeholder='Confirm Password']", confirm_pwd)
    # set login here to test incorrect confirm pwd
    set_text("//input[@placeholder='Login']", login)

def test_sign_up():
    enter_bio(
        login=user_login_01,
        full_name=user_fio_01,
        email=user_email_01,
        pwd=user_pw_01,
        confirm_pwd=user_confirm_pw_01,
    )
    #verify Submit button becomes available
    #waitForXpathDisappear("//form//button[text() = 'Submit' and contains(@class, 'disabled')]")
    waitForXpath("//form//button[text() = 'Submit' and not(contains(@class, 'disabled'))]").click()
    #verify user logged in
    waitForXpath("//span[@class='top_menu__signed-user' and text()='" + user_fio_01 +"']", 30)
    #TBD: more verification points

#https://github.com/ispras/lingvodoc-react/issues/439
def test_forbid_create_organization():
    cdriver().get(server_url + '/organizations')
    assert_xpath_absents("//button[text() = 'Add organization']",
                        "Non-administrator users should not be able to create organizations")

def test_sign_in():
    #https://github.com/ispras/lingvodoc-react/issues/732
    logout()
    refresh()
    login(user_login_01, user_pw_01)
    assert_xpath_absents("//div[starts-with(@class,'ui red message')]", timeout=5)
    #verify user logged in
    waitForXpath("//span[@class='top_menu__signed-user' and text()='" + user_fio_01 +"']", 30)
    #open my files and upload a file #702
    upload_file_in_my_file(file_01, 'Image')
    #remove file
    remove_uploaded_file(file_01)
    #verify 0 
    assert_equal(len(get_elements("//table/tbody/tr")), 0, "we should have nothing in the table")
    #upload one more file
    upload_file_in_my_file(file_01, 'Image')
    #verify that file is uploaded
    my_file_search(file_01)
    time.sleep(2)
    #verify 1 match
    assert_equal(len(get_elements("//table/tbody/tr")), 1, "we should have only 1 match in the table")

def test_deactiveate_user():
    logout()
    login(admin, password)
    #Administrator->User account activation/deactivation
    click_submenu_command(admin_name, 'User account activation/deactivation') #717
    select_user(user_login_01)
    #verify fio, email
    text_to_verify = waitForXpath("//div[contains(@class, 'search selection dropdown')]//div[contains(text(),'" + user_login_01 + "')]").text
    assert_in(user_fio_01, text_to_verify)
    assert_in(user_email_01, text_to_verify)
    assert_in('[active]', text_to_verify)
    #deactivate user
    click_button_in_dialog('Deactivate')

def test_actions_for_inactive_user():
    logout()
    login(user_login_01, user_pw_01)
    #verify user logged in
    waitForXpath("//span[@class='top_menu__signed-user' and text()='" + user_fio_01 +"']", 30)
    #verify user cannot upload and delete files #702
    open_my_files()
    assert_equal(len(get_elements("//th//button[text() = 'Browse...']")), 0, "Inactive user should be disallowed to upload files")
    assert_equal(len(get_elements("//button[text() = 'Remove']")), 0, "Inactive user should be disallowed to remove files")

def test_sign_up_error_alerts():
    enter_bio(
        login=user_login_01,
        full_name=user_fio_01,
        email=user_email_01_incorrect,
        pwd=user_pw_01,
        confirm_pwd=user_confirm_pw_01_incorrect,
    )
    #verify alert messages
    waitForXpath("//div[text() = 'Invalid email address' and contains(@class,'ui pointing')]")
    waitForXpath("//div[text() = 'Passwords do not match' and contains(@class,'ui pointing')]") #708
    #verify Submit button unavailable
    modal = waitForXpath("//div[contains(@class, 'lingvo-modal')]")
    submit = waitForXpath("//form//button[text() = 'Submit' and contains(@class, 'disabled')]")
    ### 719
    assert submit.rect['y'] + submit.rect['height'] < modal.rect['y'] + modal.rect['height'], \
           "Seems like 'Submit' button is cut"
    ###
    close_dialog_x()

def test_sign_up_error_reg():
    enter_bio(
        login=user_login_01,
        full_name=user_fio_01,
        email=user_email_01,
        pwd=user_pw_01,
        confirm_pwd=user_confirm_pw_01,
    )
    #verify Submit button becomes available
    #waitForXpathDisappear("//form//button[text() = 'Submit' and contains(@class, 'disabled')]")
    waitForXpath("//form//button[text() = 'Submit' and not(contains(@class, 'disabled'))]").click()
    #verify error
    waitForXpath("//div[contains(text(), 'The user with this login is already registered')]")
    close_dialog_x()

def test_agreement():
    # https://github.com/ispras/lingvodoc-react/issues/917
    # https://github.com/ispras/lingvodoc-react/issues/910
    open_initial_page()
    bar_xpath = "//div[text() = 'For grantees and commercial use.']/.."
    waitForXpath(bar_xpath).click()
    link_xpath = "/../div[contains(@class, 'visible')]/div[contains(@class, 'lingvo-comm-bar__desc-inner')]/a[text() = 'register']"
    href = waitForXpath(bar_xpath + link_xpath, before=1).get_attribute('href')
    # test the bar disappearing
    waitForXpath(bar_xpath).click()
    waitForXpathDisappear(bar_xpath + link_xpath)
    # check href
    config.driver.get(href)
    waitForXpath("//div[contains(text(), 'необходимо подписаться соглашение с ИСП РАН')]", 10, before=1)
    config.driver.get(server_url)

def test_right_login():
    # https://github.com/ispras/lingvodoc-react/issues/888
    date_stamp = str(datetime.datetime.now())[-4:]
    user_login = f"autotest_user_{date_stamp}_"
    fio = f"autotest_user_fio_{date_stamp}_"
    pwd = "test"

    #sign up several users
    for num in range(3):
        enter_bio(
            login=f"{user_login}{num}",
            full_name=f"{fio}{num}",
            email=f"{user_login}{num}@ispras.ru",
            pwd=pwd,
            confirm_pwd=pwd,
        )
        waitForXpath("//form//button[text() = 'Submit' and not(contains(@class, 'disabled'))]").click()

    #login and verify fio
    for i in range(10):
        num = randint(0, 2)
        logout()
        login(f"{user_login}{num}", pwd)
        # verify user logged in
        waitForXpath(f"//span[@class='top_menu__signed-user' and text()='{fio}{num}']", 30)

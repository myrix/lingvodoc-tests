# -*- coding: utf-8 -*-
import time, os, datetime, traceback

import re
import uuid
import webtest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from nose.tools import *
from nose import SkipTest # pylint: disable=unused-import
import locale_config # pylint: disable=unused-import
from locale_config import *

jenkins_job   = os.getenv("JOB_URL", "")

portal_server_url = os.environ.get("PORTAL_SERVER_URL")
if portal_server_url != None:
    server_url = portal_server_url
else:
    server_url = "http://83.149.198.62"

locale_option = "--lang=" + locale
if locale == 'en':
    language_tag = "en-US, en"
else:
    language_tag = "ru-RU, ru"

platfrom = "windows"
driver = None
browser = os.environ.get("SELENIUM_BROWSER")
admin = "modis"
username = "julianor"
password = "G59TVXu2unvbtg"
admin_name = 'Администратор'
normanskaya = 'Норманская Юлия Викторовна' 
# required for curl commands
app = None

def setup_module():
    global driver
    global browser
    global app
    browser = os.environ.get("SELENIUM_BROWSER")

    if browser == "firefox":
        firefox_options = FirefoxOptions()
        firefox_options.headless = True
        capabilities = webdriver.DesiredCapabilities().FIREFOX
        capabilities['acceptInsecureCerts'] = True
        profile = webdriver.FirefoxProfile()
        profile.set_preference('intl.accept_languages', language_tag)
        profile.set_preference('dom.webnotifications.enabled', False)
        driver = webdriver.Firefox(firefox_profile=profile, capabilities=capabilities, firefox_options=firefox_options)

    else:
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--window-size=1920x1080")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument(locale_option)
        capabilities = webdriver.DesiredCapabilities().CHROME
        capabilities['acceptSslCerts'] = True
        driver = webdriver.Chrome(desired_capabilities=capabilities, chrome_options=chrome_options)

    try:
        driver.implicitly_wait(8)
        driver.set_page_load_timeout(16)
        driver.maximize_window()
        driver.set_window_size(1920, 1080)
        driver.delete_all_cookies()
        driver.get(server_url)
        waitForXpath("//div[@id='root']", 10)
        time.sleep(2) #do not remove
        #wait_for_languages()    
        """
        language_xpath = "//div[text() = 'Languages (English)']"
        language_timeout = 60 # waiting 60*2 seconds
        while len(get_elements(language_xpath))==0 and language_timeout > 0:
            time.sleep(2) #do not remove
            language_timeout = language_timeout -1
        waitForXpath(language_xpath, 60)
        """
        login(username, password)
    except: # pylint: disable=bare-except
        teardown_module()
    app = webtest.TestApp(server_url)

def wait_for_languages(attempt = 0):
    if attempt > 5:
        print("lots of problems with getting languages")
        return
    try:
        waitForXpath("//div[text() = 'Languages (English)']", 40)
    except TimeoutException:
        driver.get(server_url)
        waitForXpath("(//div[@id='root'])", 10)
        time.sleep(2) #do not remove
        wait_for_languages(attempt + 1)


def get_elements(xpath):
    return driver.find_elements_by_xpath(xpath)

def get_element(xpath):
    try:
        elements=get_elements(xpath)
        if elements:
            return elements[0]
        return None
    except TimeoutException:
        create_screenshot(3)
        safe_print("Failed to find xpath: `" + safe_str(xpath) + "`")
        raise
    return None


def teardown_module():
    driver.quit()

def enter_credentials(user, pwd, attempt = 0):
    if attempt > 4:
        print("lots of problems with log-in, exiting")
        return
    time.sleep(1) #do not remove
    user_input = waitForXpath("//input[@name = 'login']", 8)
    user_input.clear()
    user_input.send_keys(user)
    time.sleep(1) #do not remove
    pw_input = waitForXpath("//input[@name = 'password']", 8)
    pw_input.clear()
    pw_input.send_keys(pwd)
    time.sleep(1) #do not remove
    field_login_value = waitForXpath("//input[@name = 'login']", 8).get_attribute("value")
    field_pw_value = waitForXpath("//input[@name = 'password']", 8).get_attribute("value")
    #enter credentials again if they becomes empty
    if field_login_value == '' or field_pw_value == '':
        enter_credentials(user, pwd, attempt + 1)

def login(user, pwd):
    #TBD: improve code
    waitForXpath("//div[text() = 'Sign In']", 15).click()
    time.sleep(1) #do not remove
    waitForXpath("//h1[text() = 'Please sign in']", 15)
    enter_credentials(user, pwd)
    waitForXpathDisappear("//form//button[text() = 'Submit' and contains(@class, 'disabled')]", 15)
    waitForXpath("//form//button[text() = 'Submit']").click()
    if user == 'julianor':
        user_name_to_verify = 'Норманская Юлия Викторовна' 
    else:
        user_name_to_verify = 'Администратор' 
    waitForXpath("//span[@class='top_menu__signed-user' and text()='" + user_name_to_verify +"']", 100)

def click(el):
    el.click()

def logout():
    element = waitForXpath("//div[@class = 'right menu']/div", 10)
    element.click()
    waitForXpath("//a[text() = 'Sign out']", 15).click()
    waitForXpath("//div[text() = 'Sign In']", 10)

def click_signed_user_in_top_menu(user_name):
    waitForXpath("//span[@class='top_menu__signed-user' and text()='" + user_name +"']", 10).click()

def click_submenu_command(user_name, command):
    #click user_name in top menu and from dropdown menu select command
    click_signed_user_in_top_menu(user_name)
    waitForXpath("//div[contains(@class, 'top_menu')]//a[text() = 'Requests']", 10).click()

def click_menu(menu_name):
    waitForXpath("//a/label[text() = '" + menu_name + "']/..", 10).click()

def open_lexical_view(dictionary, table_is_empty=False):
    #open Languages databases
    open_lang_db_dictionaries()

    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]", 20)
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]/..//div/div[starts-with(text(), 'View (')]")
    #click view ->Lexical Entries
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]/..//div/div[starts-with(text(), 'View (')]").click()
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]/..//div//div//a[text() = 'Lexical Entries']", 10).click()
    waitForXpath("//a[starts-with(text(), 'View published')]", 10)
    #wait for a table appearance
    if not table_is_empty:
        waitForXpath("//table[contains(@class, 'table')]/thead/tr/th[contains(@class, 'entityHeader')]", 20)

def open_lang_db_dictionaries():
    submenu(Languages_databases, 'Dictionaries')

def open_lang_db_corpora_all():
    submenu(Languages_databases, 'Language corpora')

def click_lexical_properties():
    #TBD: improve (add parameters)
    wait_for_successful_click("//div[contains(text(),'Lexical Entries')]", 20, scroll=False)
    waitForXpath("//span[contains(text(),\"'Lexical Entries' properties...\")]", 15).click()

def open_lexical_properties(dictionary, table_is_empty=False):
    open_lexical_view(dictionary, table_is_empty)
    click_lexical_properties()


def open_paradigms(dictionary):
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]", 20)
    #click view ->
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]/..//div/div[starts-with(text(), 'View (')]").click()
    waitForXpath("//li/span[contains(text(),'" + dictionary + "')]/..//a[text() = 'Paradigms']", 10).click()
    waitForXpath("//table[@class = 'ui celled padded table content']/thead/tr/th/ul/li/label[text() = 'Paradigmatic forms and contexts']", 10)


def maps_search(search_string):
    search_element = waitForXpath("//input[@placeholder='Search String']", 20)
    search_element.clear()
    search_element.send_keys(search_string)
    waitForXpath("//button[text() = 'Search']", 8).click()
    waitForXpath("//div[contains(text(),'Found ')]", 15)

def scroll_to(element):
    driver.execute_script('return arguments[0].scrollIntoView({block: "center"});', element)

def click_tasks_button():
    waitForXpath("//img[@class = 'icon-tasks']").click()

def close_tasks_by_x():
    #close tasks sidebar by clicking on [x]
    waitForXpath("//div/button/i[@class = 'lingvo-icon-close']").click()

def open_initial_page():
    # Go to initial page with languages list
    waitForXpath("//span[text() = 'Lingvodoc 3.0']", 10).click()
    waitForXpath("//a/label[contains(text(),'Languages databases')]", 10)

def open_tools(command):
    element = waitForXpath("//div[contains(text(), 'Tools')]/../i", 10)
    scroll_to(element)
    waitForXpath("//div[contains(text(), 'Tools')]/../i", 10).click()
    time.sleep(1) #do not remove
    waitForXpath("//div[contains(text(), '"+ command +"')]", 10).click()    
    time.sleep(1) #do not remove

def close_dialog_x():
    waitForXpath("//i[contains(@class, 'close icon')]").click()
    time.sleep(1)

def click_button_in_dialog(button_name):
    waitForXpath("//div[@class='actions']//button[text() = '" + button_name + "']", 10).click()

def submenu(main_menu, sub_menu):
    click_menu(main_menu)
    waitForXpath("//a/label[text() = '" + sub_menu + "']/..", 8).click()
    time.sleep(1)

def open_dictionaries():
    submenu('Dashboard', 'Dictionaries')
    # waiting for the page to load
    waitForXpath("//div[contains(@class, 'active tab lingvo-tab__pane')]/div/div/div[@role = 'list' and count(./div[@role = 'listitem']) > 0]", 10)

def delete_dictionary(dictionary_name):
    open_initial_page()
    open_dictionaries()
    time.sleep(1)
    #in My dictionaries tab
    waitForXpath("//div[text() = '" + dictionary_name + "']", 35).click()
    waitForXpath("//div[text() = 'Remove dictionary']").click()
    #verify dictionary has been deleted
    waitForXpathDisappear("//div[text() = '" + dictionary_name + "']", 10)
    assert_equal(len(get_elements("//div[text() = '" + dictionary_name + "']")), 0, "there should be no dictionary in the list")

def open_corpora():
    submenu('Dashboard', 'Corpora')
    # waiting for the page to load
    waitForXpath("//div[contains(@class, 'active tab lingvo-tab__pane')]/div/div/div[@role = 'list' and count(./div[@role = 'listitem']) > 0]", 10)

def delete_corpus(corpus_name):
    open_initial_page()
    open_corpora()
    #in My corpora tab
    waitForXpath("//div[text() = '" + corpus_name + "']", 35).click()
    time.sleep(1) #do not remove
    waitForXpath("//div[text() = 'Remove dictionary']").click()
    #verify corpora has been deleted
    waitForXpathDisappear("//div[text() = '" + corpus_name + "']", 30)
    assert_equal(len(get_elements("//div[text() = '" + corpus_name + "']")), 0, "there should be no corpora in the list")

def check_text_of_element(xpath, timeout, regex, assert_msg=""):
    element = waitForXpath(xpath, timeout)
    match = re.match(regex, element.text)
    assert_is_not_none(match, assert_msg)


def assert_xpath_found(xpath, timeout, assert_msg=""):
    # asserts if element found
    # please note that presence_of_element_located() is used here instead of visibility_of_element_located()
    found = True
    try:
        WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.XPATH, xpath)))
    except: # pylint: disable=bare-except
        found = False
    assert not found, assert_msg


def wait_for_successful_click(xpath, timeout, scroll=True):
    start = time.time()
    while time.time() - start < timeout:
        try:
            elt = waitForXpath(xpath, 1)
            if scroll:
                scroll_to(elt)
            elt.click()
        except Exception as exc: # pylint: disable=broad-except
            pass
        else:
            return
    raise exc


def get_xpath_from_element(element):
    return driver.execute_script("gPt=function(c){if(c.id!==''){return'id(\"'+c.id+'\")'}if(c===document.body){return c.tagName}var a=0;var e=c.parentNode.childNodes;for(var b=0;b<e.length;b++){var d=e[b];if(d===c){return gPt(c.parentNode)+'/'+c.tagName.toLowerCase()+'['+(a+1)+']'}if(d.nodeType===1&&d.tagName===c.tagName){a++}}};return gPt(arguments[0]);", element)


def generate_unique_name(length=7):
    return uuid.uuid4().hex[:length]


def get_auth_header(login, password):
    res = app.post('/api/signin',
                   params='{"login":"%s","password":"%s"}' % (login, password),
                   content_type='application/json')
    headers = str(res.headers)
    auth_tkt  = re.match('.*(auth_tkt[^;]*).*', headers).group(1)
    client_id = re.match('.*(client_id=\d+).*', headers).group(1)
    locale_id = re.match('.*(locale_id=\d+).*', headers).group(1)
    return '{locale_id}; {auth_tkt}; {client_id}'.format(locale_id=locale_id,
                                                         auth_tkt=auth_tkt,
                                                         client_id=client_id)


def get_admin_header():
    return get_auth_header(admin, password)


def my_file_search(search_string):
    search_input = waitForXpath("//input[@placeholder = '" + Search + "']")
    search_input.clear()
    search_input.send_keys(search_string)
    waitForXpath("//table/tbody/tr/td/a[text() = '" + search_string + "']")
    time.sleep(1)


def waiting_for_table_to_appear():
    waitForXpath("//th/ul/li/label[contains(text(), 'Word')]", 15)

def get_current_url():
    return driver.current_url

def safe_try_(test_function, *args):
    try:
        return test_function(*args)
    except :
        None
    return None

def try_(test_function, *args):
    try:
        return test_function(*args)
    except TimeoutException:
        create_screenshot(3)
        raise
    except AssertionError:
        create_screenshot(3)
        raise
    except :
        create_screenshot(3)
        raise

def create_screenshot(levFunction=2):
    function_name =  traceback.extract_stack(None, levFunction)[0][2]
    date_stamp = str(datetime.datetime.now())
    date_stamp = date_stamp.replace(" ", "_").replace(":", "_").replace("-", "_")
    screenshot_name_to_save = "./Screenshots/" + date_stamp + "_" + function_name + ".png"
    print("Screenshot is taken: " + screenshot_name_to_save)
    driver.save_screenshot(screenshot_name_to_save)
    if jenkins_job :
        print("Screenshot URL: " + jenkins_job + "ws/frontend/" +screenshot_name_to_save) # in Jenkins execution it will print URL also
    else:
        print ("Failed on URL", get_current_url())

def waitForXpathDisappear(xpath, timeout=5,) :
    return WebDriverWait(driver, timeout).until_not(EC.visibility_of_element_located((By.XPATH, xpath)))

def waitForXpath(xpath, timeout=5) :
    try:
        return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located((By.XPATH, xpath)))
    except TimeoutException:
        create_screenshot(3)
        safe_print("Failed to find xpath: `" + safe_str(xpath) + "`")
        raise
        
def safe_print(text):
    try: 
        print(text)
    except Exception:   #pylint: disable=broad-except
        None            #pylint: disable=pointless-statement
    
def safe_str(obj):
    try: 
        return str(obj)
    except UnicodeEncodeError:
        return str(obj.encode('utf-8', 'ignore'))
    return ""

def waitForUnclickableXpath(xpath, timeout=5,) :
    return WebDriverWait(driver, timeout).until_not(EC.element_to_be_clickable((By.XPATH, xpath)))

def waitForClickableXpath(xpath, timeout=5) :
    return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable((By.XPATH, xpath)))

def search_for(search_string):
    search_element = waitForXpath("//form//input[@placeholder='Search']", 20)
    search_element.clear()
    search_element.send_keys(search_string)
    time.sleep(1)
    ActionChains(driver).send_keys(Keys.RETURN).perform()
    time.sleep(1)

def click_button_in_dialog(button_name):
    waitForXpath("//div[contains(@class,'visible active')]//div[contains(@class,'actions')]/button[text() = '" + button_name + "']").click()

def dashboard_create_dictionary_open():
    submenu('Dashboard', 'Create dictionary')
    time.sleep(1) #do not remove
    waitForXpath("//div[contains(@class,'ui header') and text() = 'Please, select the parent language']", 30)

def select_parent_language(parent_language):
    #verify languages loaded
    waitForXpath("//span[text() = '" + parent_language + "']/../..//button[text() = 'Select']", 20).click()
    time.sleep(1)
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    time.sleep(1)
    #verify that dictionary name and metadata is opened
    waitForXpath("//div[text() = 'Add one or more translations']")

def dictionary_name_and_metadata(dictionary_name):
    #add more translation click Add button
    waitForXpath("//button[text() = 'Add']").click()
    time.sleep(1)
    #enter translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(dictionary_name)
    time.sleep(1)
    #verify Next Step appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Next Step']").click()
    time.sleep(1)
    #verify that add perspective is opened
    waitForXpath("//div[text() = 'Add one or more perspectives']")

def dictionary_markup_perspective_add(perspective_name):
    #add perspective
    waitForXpath("//button[text() = 'Add perspective']").click()
    time.sleep(1)
    waitForXpath("//button[text() = 'Add']").click()
    time.sleep(1)
    #enter perspective translation field
    input_field = waitForXpath("//div[contains(@class, 'ui action input')]/input")
    input_field.clear()
    input_field.send_keys(perspective_name)

    #add new column
    waitForXpath("//button[text() = 'Add new column']").click()
    #select markup
    waitForXpath("//div[text() = 'Fields']/following-sibling::div//div[@class = 'ui selection dropdown']").click()
    time.sleep(1)
    waitForXpath("//div[@class = 'visible menu transition']//span[text() = 'Markup']").click()
    #verify Create appeared
    waitForXpath("//button[contains(@class, 'ui fluid button') and text() = 'Create']").click()
    time.sleep(1)
    #verify that dictionary created
    waitForXpath("//div[text() = 'Dictionary created']")

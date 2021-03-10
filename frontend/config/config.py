# -*- coding: utf-8 -*-
import time, os, datetime, traceback


# for selenium.common.exceptions
import selenium

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from nose.tools import *
from nose import SkipTest
import locale_config
from locale_config import *
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.common.exceptions import TimeoutException
import re
import subprocess
import platform
import uuid
import webtest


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
        driver.implicitly_wait(4)
        driver.maximize_window()
        driver.set_window_size(1920, 1080)
        driver.delete_all_cookies()
        driver.get(server_url)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@id='root']")))
        time.sleep(2) #do not remove
        wait_for_languages()    
        """
        language_xpath = "//div[text() = 'Languages (English)']"
        language_timeout = 60 # waiting 60*2 seconds
        while len(get_elements(language_xpath))==0 and language_timeout > 0:
            time.sleep(2) #do not remove
            language_timeout = language_timeout -1
        WebDriverWait(driver, 60).until(EC.visibility_of_element_located((By.XPATH, language_xpath)))
        """
        login(username, password)
    except:
        teardown_module()
    app = webtest.TestApp(server_url)

def wait_for_languages(attempt = 0):
    if attempt > 5:
        print "lots of problems with getting languages"
        return
    try:
        WebDriverWait(driver, 40).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Languages (English)']")))
    except TimeoutException as ex:
        driver.get(server_url)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "(//div[@id='root'])")))
        time.sleep(2) #do not remove
        wait_for_languages(attempt + 1)


def get_elements(xpath):
    return driver.find_elements_by_xpath(xpath)

def get_element(xpath):
    return get_elements(xpath)[0]


def teardown_module():
    driver.quit()

def enter_credentials(user, pwd, attempt = 0):
    if attempt > 4:
        print "lots of problems with log-in, exiting"
        return
    time.sleep(1) #do not remove
    user_input = WebDriverWait(driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//input[@name = 'login']")))
    user_input.clear()
    user_input.send_keys(user)
    time.sleep(1) #do not remove
    pw_input = WebDriverWait(driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//input[@name = 'password']")))
    pw_input.clear()
    pw_input.send_keys(pwd)
    time.sleep(1) #do not remove
    field_login_value = WebDriverWait(driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//input[@name = 'login']"))).get_attribute("value")
    field_pw_value = WebDriverWait(driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//input[@name = 'password']"))).get_attribute("value")
    #enter credentials again if they becomes empty
    if field_login_value == '' or field_pw_value == '':
        enter_credentials(user, pwd, attempt + 1)

def login(user, pwd):
    #TBD: improve code
    element = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'User']")))
    element.click()
    si_button = WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[text() = 'Sign In']")))
    si_button.click()
    time.sleep(1) #do not remove
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = 'Please sign in']")))
    enter_credentials(user, pwd)
    WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, "//form//button[text() = 'Submit']"))).click()
    if user == 'julianor':
        user_name_to_verify = u'Норманская Юлия Викторовна' 
    else:
        user_name_to_verify = u'Администратор' 
    WebDriverWait(driver, 100).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'menu')]/div/div[text()='" + user_name_to_verify +"']")))

def logout():
    element = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'right menu']/div")))
    element.click()
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//a[text() = 'Sign out']"))).click()
    anauth_user = 'User'
    WebDriverWait(driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'menu')]/div/span[text()='" + anauth_user +"']")))

def click_menu(menu_name):
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'top-section-selector_icon']/div/label[text() = '" + menu_name + "']/../a"))).click()

def open_lexical_view(dictionary, table_is_empty=False):
    #open Languages databases
    open_lang_db_dictionaries()

    WebDriverWait(driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dictionary + "')]")))
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dictionary + "')]/..//div/div[starts-with(text(), 'View (')]")))
    #click view ->Lexical Entries
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dictionary + "')]/..//div/div[starts-with(text(), 'View (')]"))).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dictionary + "')]/..//div//div//a[text() = 'Lexical Entries']"))).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//a[starts-with(text(), 'View published')]")))
    #wait for a table appearance
    if not table_is_empty:
        WebDriverWait(driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//table[contains(@class, 'table')]/thead/tr/th[contains(@class, 'entityHeader')]")))

def open_lang_db_dictionaries():
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div/label[contains(text(),'" + Languages_databases +"')]/../a"))).click()
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[@href = '/dashboard/dictionaries_all']"))).click()

def open_lang_db_corpora_all():
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div/label[contains(text(),'" + Languages_databases +"')]/../a"))).click()
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//a[@href = '/corpora_all']"))).click()

def open_lexical_properties(dictionary, table_is_empty=False):
    open_lexical_view(dictionary, table_is_empty)
    wait_for_successful_click("//div[contains(text(),'Lexical Entries')]", 20, scroll=False)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(),\"'Lexical Entries' properties...\")]"))).click()


def open_paradigms(dictionary):
    WebDriverWait(driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dictionary + "')]")))
    #click view ->
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//li/span[contains(text(),'" + dictionary + "')]/..//div/div[starts-with(text(), 'View (')]"))).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH,"//li/span[contains(text(),'" + dictionary + "')]/..//a[text() = 'Paradigms']"))).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//table[@class = 'ui celled padded table content']/thead/tr/th/ul/li/label[text() = 'Paradigmatic forms and contexts']")))


def maps_search(search_string):
    search_element = WebDriverWait(driver, 20).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Search String']")))
    search_element.clear()
    search_element.send_keys(search_string)
    WebDriverWait(driver, 8).until(EC.visibility_of_element_located((By.XPATH, "//button[text() = 'Search']"))).click()
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Found ')]")))

def scroll_to(element):
    driver.execute_script('return arguments[0].scrollIntoView({block: "center"});', element)


def open_initial_page():
    # Go to initial page with languages list
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Lingvodoc 3.0']"))).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div/label[contains(text(),'Languages databases')]")))

def open_tools(command):
    element = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Tools')]/../i")))
    scroll_to(element)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), 'Tools')]/../i"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[contains(text(), '"+ command +"')]"))).click()    
    time.sleep(1) #do not remove

def close_dialog():
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//i[contains(@class, 'close icon')]"))).click()
    time.sleep(1)

def open_dictionaries():
    click_menu('Dashboard')
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Dictionaries']/../a"))).click()
    # waiting for the page to load
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui bottom attached segment active tab']/div/div/div[@role = 'list' and count(./div[@role = 'listitem']) > 0]")))

def delete_dictionary(dictionary_name):
    open_initial_page()
    open_dictionaries()
    #in My dictionaries tab
    WebDriverWait(driver, 35).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = '" + dictionary_name + "']"))).click()
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Remove dictionary']"))).click()
    #verify dictionary has been deleted
    WebDriverWait(driver, 10).until_not(EC.visibility_of_element_located((By.XPATH, "//div[text() = '" + dictionary_name + "']")))
    assert_equal(len(driver.find_elements_by_xpath("//div[text() = '" + dictionary_name + "']")), 0, "there should be no dictionary in the list")

def open_corpora():
    click_menu('Dashboard')
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'img-block']//p[text() = 'Corpora']/../a"))).click()
    # waiting for the page to load
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//div[@class = 'ui bottom attached segment active tab']/div/div/div[@role = 'list' and count(./div[@role = 'listitem']) > 0]")))

def delete_corpus(corpus_name):
    open_initial_page()
    open_corpora()
    #in My corpora tab
    WebDriverWait(driver, 35).until(EC.visibility_of_element_located((By.XPATH, "//div[text() = '" + corpus_name + "']"))).click()
    time.sleep(1) #do not remove
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//span[text() = 'Remove dictionary']"))).click()
    #verify corpora has been deleted
    WebDriverWait(driver, 30).until_not(EC.visibility_of_element_located((By.XPATH, "//div[text() = '" + corpus_name + "']")))
    assert_equal(len(driver.find_elements_by_xpath("//div[text() = '" + corpus_name + "']")), 0, "there should be no corpora in the list")

def check_text_of_element(xpath, timeout, regex, assert_msg=""):
    element = WebDriverWait(driver, timeout).until(EC.visibility_of_element_located((By.XPATH, xpath)))
    match = re.match(regex, element.text)
    assert_is_not_none(match, assert_msg)


def assert_xpath_found(xpath, timeout, assert_msg=""):
    # asserts if element found
    # please note that presence_of_element_located() is used here instead of visibility_of_element_located()
    found = True
    try:
        WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.XPATH, xpath)))
    except:
        found = False
    assert not found, assert_msg


def wait_for_successful_click(xpath, timeout, scroll=True):
    start = time.time()
    while time.time() - start < timeout:
        try:
            elt = WebDriverWait(driver, 1).until(EC.visibility_of_element_located((By.XPATH, xpath)))
            if scroll:
                scroll_to(elt)
            elt.click()
        except Exception as exc:
            pass
        else:
            return
    raise exc


def get_xpath_from_element(element):
    return driver.execute_script("gPt=function(c){if(c.id!==''){return'id(\"'+c.id+'\")'}if(c===document.body){return c.tagName}var a=0;var e=c.parentNode.childNodes;for(var b=0;b<e.length;b++){var d=e[b];if(d===c){return gPt(c.parentNode)+'/'+c.tagName.toLowerCase()+'['+(a+1)+']'}if(d.nodeType===1&&d.tagName===c.tagName){a++}}};return gPt(arguments[0]);", element)


def generate_unique_name(len=7):
    return uuid.uuid4().hex[:len]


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
    search_input = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder = '" + Search + "']")))
    search_input.clear()
    search_input.send_keys(search_string)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//table/tbody/tr/td/a[text() = '" + search_string + "']")))
    time.sleep(1)


def waiting_for_table_to_appear():
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.XPATH, "//th/ul/li/label[contains(text(), 'Word')]")))

def try_catch(test_function):
    try:
        test_function()
    except TimeoutException as err:
        create_screenshot(3)
        raise
    except AssertionError as err:
        create_screenshot(3)
        raise

def create_screenshot(levFunction=2):
    function_name =  traceback.extract_stack(None, levFunction)[0][2]
    date_stamp = str(datetime.datetime.now())
    date_stamp = date_stamp.replace(" ", "_").replace(":", "_").replace("-", "_")
    screenshot_name_to_save = "Screenshots_" + date_stamp + "_" + function_name +  ".png"
    print("Screenshot is taken: " + screenshot_name_to_save)
    driver.save_screenshot(screenshot_name_to_save)


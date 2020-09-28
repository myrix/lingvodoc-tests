# -*- coding: utf-8 -*- 
import json, os

portal_locale = os.environ.get("PORTAL_LOCALE")
if portal_locale != None:
    locale = portal_locale
else:
    locale="en"

portal_locale_path = os.environ.get("PORTAL_LOCALE_PATH")
if portal_locale_path != None:
    locale_path = portal_locale_path
else:
    locale_path = './config/'

context_json = file(locale_path + locale + '.json').read().decode('utf-8-sig')
locale_array = json.loads(context_json)

#Additional variables
if locale == "ru":
    Start_typing_language_name = u'Start typing language name'
    Cancel = u'Закрыть'
    Lexical_entries = u'Lexical Entries'
    Cognate_analysis = u'Cognate analysis'
    Cognate_suggestions = u'Cognate suggestions'
    Cognate_multi_lang_analysis = u'Cognate multi-language analysis'
    Cognate_multi_language_suggestions = u'Cognate multi-language suggestions'
    Cognate_multi_lang_reconstruction = u'Cognate multi-language reconstruction'
    Phonemic_analysis = u'Phonemic analysis'
    Search = u'Поиск'
    Browse = u'Обзор...'
    Upload = u'Загрузить'
    Saving_dictionary = 'Saving dictionary task is launched. Please check out tasks for details.'
    Dictionaries = u'Словари'
    Languages_databases = u'Languages databases'
    Support = u'Support'
else:
    Start_typing_language_name = u'Начните вводить название языка'
    Cancel = u'Cancel'
    Lexical_entries = u'Lexical Entries'
    Cognate_analysis = u'Cognate analysis'
    Cognate_suggestions = u'Cognate suggestions'
    Cognate_multi_lang_analysis = u'Cognate multi-language analysis'
    Cognate_multi_language_suggestions = u'Cognate multi-language suggestions'    
    Cognate_multi_lang_reconstruction = u'Cognate multi-language reconstruction'
    Phonemic_analysis = u'Phonemic analysis'
    Search = u'Search'
    Browse = u'Browse...'
    Upload = u'Upload'
    Saving_dictionary = 'Saving dictionary task is launched. Please check out tasks for details.'
    Dictionaries = u'Dictionaries'
    Languages_databases = u'Languages databases'
    Support = u'Support'
    
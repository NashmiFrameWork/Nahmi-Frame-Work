from playwright.sync_api import sync_playwright, TimeoutError
from playwright_stealth import Stealth
from rich import print
import os

def get_target_usually_info():
    data1= {}
    data1["first_name"] = input("ENTER FIRST NAME :").strip()
    data1["middle_name"] = input("ENTER MIDDLE NAME :").strip()
    data1["last_name"] = input("ENTER LAST NAME :").strip()
    data1["knickname"] = input("ENTER KNICKNAME :").strip()
    data1["Gender"] = input("ENTER GENDER :").strip()
    return data1
def get_namber_info():
    data2= {}
    data2["Birth_year"] = input("ENTER BIRTH YEAR :").strip()
    data2["Birth_month"] = input("ENTER BIRTH MONTH :").strip()
    data2["Birth_day"] = input("ENTER BIRTH DAY :").strip()
    data2["significant_year"] = input("ENTER SIGNIFICANT YEAR :").strip()
    data2["favorite_year"] = input("ENTER FAVORITE YEAR :").strip()
    data2["full_phone_number_without_country_code"] = input("ENTER FULL PHONE NUMBER WITHOUT COUNTRY CODE :").strip()
    data2["special_number"] = input("ENTER SPECIAL NUMBER :").strip()
    return data2

def private_life_info():
    data3= {}
    data3["partner_spouse_name"] = input("ENTER PARTNER or SPOUSE NAME :").strip()
    data3["children_name"] = input("ENTER CHILDREN NAME :").strip()
    data3["favorite_club"] = input("ENTER FAVORITE CLUB :").strip()
    data3["hobby"] = input("ENTER HOBBY :").strip()
    data3["job_titale"] = input("ENTER JOB TITALE :").strip()
    data3["city"] = input("ENTER CITY :").strip()
    data3["country"] = input("ENTER COUNTRY :").strip()
    data3["social_media_account"] = input("ENTER SOCIAL MEDIA ACCOUNT :").strip()
    data3["Email_perfix"] = input("ENTER EMAIL PREFIX :").strip() 
    data3["previous_password"] = input("ENTER PREVIOUS PASSWORD :").strip()   
    return data3
all_target_info = {}
all_target_info.update(get_target_usually_info())
all_target_info.update(get_namber_info())
all_target_info.update(private_life_info())
print(all_target_info)
 
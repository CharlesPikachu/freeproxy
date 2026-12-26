'''
Function:
    Implementation of IPLocater
Author:
    Zhenchao Jin
WeChat Official Account (微信公众号):
    Charles的皮卡丘
'''
import os
import random
import requests


'''IPLocater'''
class IPLocater:
    DEFAULT_HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
    '''locate'''
    @staticmethod
    def locate(ip: str) -> str:
        # https://ipinfo.io/{ip}/json
        def api1_func(ip: str) -> str:
            try: (resp := requests.get(f'https://ipinfo.io/{ip}/json', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['country']).upper()
            except Exception: country_code = ""
            return country_code
        # https://api.ipquery.io/{ip}
        def api2_func(ip: str) -> str:
            try: (resp := requests.get(f'https://api.ipquery.io/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['location']['country_code']).upper()
            except Exception: country_code = ""
            return country_code
        # https://api.ip.sb/geoip/{ip}
        def api3_func(ip: str) -> str:
            try: (resp := requests.get(f'https://api.ip.sb/geoip/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['country_code']).upper()
            except Exception: country_code = ""
            return country_code
        # http://demo.ip-api.com/json/{ip}
        def api4_func(ip: str) -> str:
            try: (resp := requests.get(f'http://demo.ip-api.com/json/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['countryCode']).upper()
            except Exception: country_code = ""
            return country_code
        # https://api.country.is/{ip}
        def api5_func(ip: str) -> str:
            try: (resp := requests.get(f'https://api.country.is/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['country']).upper()
            except Exception: country_code = ""
            return country_code
        # http://ip-api.com/json/{ip}
        def api6_func(ip: str) -> str:
            try: (resp := requests.get(f'http://ip-api.com/json/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['countryCode']).upper()
            except Exception: country_code = ""
            return country_code
        # https://api.db-ip.com/v2/free/{ip}
        def api7_func(ip: str) -> str:
            try: (resp := requests.get(f'https://api.db-ip.com/v2/free/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['countryCode']).upper()
            except Exception: country_code = ""
            return country_code
        # https://free.freeipapi.com/api/json/{ip}
        def api8_func(ip: str) -> str:
            try: (resp := requests.get(f'https://free.freeipapi.com/api/json/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['countryCode']).upper()
            except Exception: country_code = ""
            return country_code
        # https://ipwhois.app/json/{ip}?format=json/
        def api9_func(ip: str) -> str:
            try: (resp := requests.get(f'https://ipwhois.app/json/{ip}?format=json/', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['country_code']).upper()
            except Exception: country_code = ""
            return country_code
        # http://ip-api.com/json/{ip}?fields=status,countryCode
        def api10_func(ip: str) -> str:
            try: (resp := requests.get(f'http://ip-api.com/json/{ip}?fields=status,countryCode', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['countryCode']).upper()
            except Exception: country_code = ""
            return country_code
        # https://ipwho.is/{ip}
        def api11_func(ip: str) -> str:
            try: (resp := requests.get(f'https://ipwho.is/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['country_code']).upper()
            except Exception: country_code = ""
            return country_code
        # https://get.geojs.io/v1/ip/geo/{ip}.json
        def api12_func(ip: str) -> str:
            try: (resp := requests.get(f'https://get.geojs.io/v1/ip/geo/{ip}.json', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['country_code']).upper()
            except Exception: country_code = ""
            return country_code
        # https://ipconfig.is/json/{ip}
        def api13_func(ip: str) -> str:
            try: (resp := requests.get(f'https://ipconfig.is/json/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['country_code']).upper()
            except Exception: country_code = ""
            return country_code
        # https://api.i.pn/json/{ip}
        def api14_func(ip: str) -> str:
            try: (resp := requests.get(f'https://api.i.pn/json/{ip}', headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status(); country_code = str(resp.json()['countryCode']).upper()
            except Exception: country_code = ""
            return country_code
        # https://api.ip2location.io/?ip={ip}
        def api15_func(ip: str) -> str:
            try:
                params = {'ip': ip}
                if api_key := os.environ.get('IP2LOCATION_API_KEY'): params['key'] = api_key
                (resp := requests.get('https://api.ip2location.io/', params=params, headers=IPLocater.DEFAULT_HEADERS, timeout=10)).raise_for_status()
                country_code = str(resp.json()['country_code']).upper()
            except Exception: country_code = ""
            return country_code
        # random select one api to locate
        for _ in range(10):
            country_code = random.choice([api1_func, api2_func, api3_func, api4_func, api5_func, api6_func, api7_func, api8_func, api9_func, api10_func, api11_func, api12_func, api13_func, api14_func, api15_func])(ip=ip)
            if country_code: return country_code
        # too many tries, return ""
        return ""
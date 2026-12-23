import requests
import re
import json
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def query_cis(keyword, year="115", term="1"):
    url = f"https://cis.ncu.edu.tw/Course/main/query/byKeywords?year={year}&fall_spring={term}&selectDept=&keyword={keyword}&week=&day=&crs_lang_no=0&query=%E6%9F%A5%E8%A9%A2"
    r = requests.get(url, verify=False, timeout=10)
    rows = re.findall(r'<tr\b[^>]*>(.*?)</tr>', r.text, re.DOTALL | re.I)
    items = []
    for row in rows:
        cells = re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>', row, re.DOTALL | re.I)
        clean = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', c)).strip() for c in cells]
        if len(clean) >= 6 and ('Syllabus' in clean[-1] or '大綱' in clean[-1]) and 'Serial Number' not in clean[0]:
            items.append({
                'serial_and_code': clean[0],
                'name': clean[1],
                'instructor': clean[2],
                'credit': clean[3],
                'time_location': clean[4],
                'req': clean[5]
            })
    return items

keywords = [
    'IM2046', 'IM2011', 'MT1011', 'MT2041', 'CC0141',
    'GS4110', '地球物理', '導師班', '服務學習'
]

results = {}
for k in keywords:
    results[k] = query_cis(k)

with open('_Tools/cis_query_results.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("Saved query results to _Tools/cis_query_results.json")


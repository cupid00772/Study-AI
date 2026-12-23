import requests
import json
import re
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from eeclass_crawler import create_session, load_config

cfg = load_config()
s = create_session(cookie=cfg.get('cookie'), account=cfg.get('account'), password=cfg.get('password'))

course_ids = ['41725', '41741', '41265', '41261', '41079', '40254', '42168', '42869', '30025']

results = {}

for cid in course_ids:
    url = f'https://ncueeclass.ncu.edu.tw/course/info/{cid}'
    r = s.get(url, timeout=10)
    if r.status_code != 200:
        url = f'https://ncueeclass.ncu.edu.tw/course/{cid}'
        r = s.get(url, timeout=10)
    
    # extract title, instructor, serial, etc.
    title_m = re.search(r'<title>(.*?)</title>', r.text, re.I)
    title = title_m.group(1).strip() if title_m else ''
    
    # search for key text
    texts = re.findall(r'<div[^>]*>(.*?)</div>', r.text, re.DOTALL)
    details = []
    for t in texts:
        clean = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip()
        if any(w in clean for w in ['授課', '教師', '學分', '課號', '班級', '代碼', '時間', '地點', '週']):
            if len(clean) < 120 and clean not in details:
                details.append(clean)
    
    results[cid] = {
        'title': title,
        'details': details[:10]
    }

print(json.dumps(results, ensure_ascii=False, indent=2))


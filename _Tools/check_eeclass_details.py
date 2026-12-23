import requests
import re
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from eeclass_crawler import create_session, load_config

cfg = load_config()
s = create_session(cookie=cfg.get('cookie'), account=cfg.get('account'), password=cfg.get('password'))

course_ids = ['30025', '42869', '42168', '41079', '41741', '41261', '41265', '41725', '40254']

for cid in course_ids:
    url = f'https://ncueeclass.ncu.edu.tw/course/{cid}'
    rc = s.get(url, timeout=10)
    title = re.search(r'<title>(.*?)</title>', rc.text)
    t_text = title.group(1).strip() if title else 'No Title'
    
    # search for professor, course code, breadcrumb, etc.
    breadcrumb = re.findall(r'<ol class=[\'"]breadcrumb[\'"][^>]*>(.*?)</ol>', rc.text, re.DOTALL)
    bc_clean = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', breadcrumb[0])).strip() if breadcrumb else ''
    
    # search for teacher
    prof = re.findall(r'(\w+[\u4e00-\u9fa5]+)\s*(?:教授|副教授|助理教授|講師|老師)', rc.text)
    # also search for course code pattern like IM2046, 94002, etc.
    codes = re.findall(r'\b[A-Z]{2}\d{4}[A-Z0-9\-]*\b', rc.text)
    
    print(f"CID {cid}: Title=[{t_text}] Breadcrumb=[{bc_clean}] Codes={codes[:5]}")


import sys, os
sys.path.append(os.path.abspath('_Tools'))
from eeclass_crawler import create_session, load_config
import re

cfg = load_config()
s = create_session(cookie=cfg.get('cookie'), account=cfg.get('account'), password=cfg.get('password'))

res = s.get('https://ncueeclass.ncu.edu.tw/course/41261/material', timeout=10)
print('Status code:', res.status_code)
matches = re.findall(r'<a[^>]+href=[\'"]/course/41261/material/(\d+)[\'"][^>]*>(.*?)</a>', res.text, re.DOTALL)
print(f'Found {len(matches)} materials on eeclass for 41261:')
for mid, title in matches:
    clean_title = re.sub(r'<[^>]+>', '', title).strip()
    if clean_title:
        print(f'  [{mid}] {clean_title}')


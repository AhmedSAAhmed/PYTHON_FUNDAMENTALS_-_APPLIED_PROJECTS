import json, concurrent.futures, urllib.request
from bs4 import BeautifulSoup
def compare(page):
    try:
        for retry in range(5):
            try:
                soup=BeautifulSoup(urllib.request.urlopen(page['url'],timeout=15).read(),'html.parser')
                break
            except OSError:
                if retry==4: raise
        headings=[]
        for h in soup.select("article h1,article h2,article h3,article h4,article h5"):
            parent=h.find_parent("section")
            if parent:
                headings.append([parent.get('id'),h.get_text().rstrip('¶#').strip()])
        return page['url'],len(headings),headings==page['sec'],[(a,b) for a,b in zip(headings,page['sec']) if a!=b][:1]
    except Exception as e:
        return page['url'],str(e)
with concurrent.futures.ThreadPoolExecutor(2) as pool:
    results=list(pool.map(compare,json.load(open('sources.json',encoding='utf8'))))
print(json.dumps(results,ensure_ascii=True))

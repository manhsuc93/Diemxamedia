#!/usr/bin/env python3
"""Fetch public article listings only; preserve source links and short summaries."""
import json, re, html, urllib.request, urllib.parse
from html.parser import HTMLParser
from datetime import datetime, timezone

SOURCES = {
 "gospel": ("https://www.giaophanthaibinh.net/", "giaophanthaibinh.net"),
 "diocese": ("https://www.giaophanthaibinh.net/", "giaophanthaibinh.net"),
 "vatican": ("https://www.vaticannews.va/vi.html", "vaticannews.va"),
}
class Extract(HTMLParser):
 def __init__(self, base):
  super().__init__(); self.base=base; self.links=[]; self.cur=None; self.capture=False; self.text=[]
 def handle_starttag(self, tag, attrs):
  a=dict(attrs)
  if tag=="a" and a.get("href"):
   url=urllib.parse.urljoin(self.base,a["href"])
   if url.startswith("https://") and any(d in urllib.parse.urlparse(url).netloc for d in ("giaophanthaibinh.net","vaticannews.va")):
    self.cur={"url":url,"title":""}; self.capture=True
 def handle_data(self,data):
  if self.capture and self.cur: self.cur["title"] += " "+data.strip()
 def handle_endtag(self,tag):
  if tag=="a" and self.capture and self.cur:
   title=re.sub(r"\s+"," ",html.unescape(self.cur["title"])).strip()
   if len(title)>18 and not any(x in title.lower() for x in ("trang chủ","đọc thêm","rss","tìm kiếm")):
    self.cur["title"]=title
    if self.cur not in self.links:self.links.append(self.cur)
   self.cur=None;self.capture=False
def fetch(url):
 req=urllib.request.Request(url,headers={"User-Agent":"DiemXaMedia/1.0 (news index; contact site owner)"})
 with urllib.request.urlopen(req,timeout=25) as r:return r.read().decode("utf-8","replace")
def collect(key):
 url,domain=SOURCES[key]
 parser=Extract(url); parser.feed(fetch(url))
 seen=set(); out=[]
 for x in parser.links:
  title=x["title"]
  if key=="gospel" and not any(w in title.lower() for w in ("ngày","lời chúa","gia đình cầu nguyện với lời chúa","tin mừng")): continue
  if key=="diocese" and any(w in title.lower() for w in ("lời chúa","thứ hai tuần","thứ ba tuần","thứ tư tuần","thứ năm tuần","thứ sáu tuần","thứ bảy tuần")): continue
  if x["url"] in seen: continue
  seen.add(x["url"])
  out.append({"title":title,"url":x["url"],"date":"","summary":"Bài viết mới từ "+domain+". Mở liên kết để đọc toàn văn tại nguồn chính thức.","source":domain})
  if len(out)>=12:break
 return out
data={"updated_at":datetime.now(timezone.utc).isoformat(),"gospel":[],"diocese":[],"vatican":[]}
for key in data:
 if key=="updated_at":continue
 try:data[key]=collect(key)
 except Exception as e: print("WARNING",key,e)
with open("data/news.json","w",encoding="utf-8") as f:json.dump(data,f,ensure_ascii=False,indent=2)
print("Updated:",data["updated_at"],{k:len(v) for k,v in data.items() if isinstance(v,list)})

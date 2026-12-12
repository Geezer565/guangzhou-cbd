import xml.etree.ElementTree as et
import math,collections
import gzip
from pathlib import Path
with gzip.open(Path(__file__).resolve().parents[1]/'data'/'guangzhou.osm.gz','rb') as map_data:
 root=et.parse(map_data).getroot()
def tags(a):return {i.get("k"):i.get("v") for i in a.findall("tag")}
def pt(n):return ((float(n.get("lon"))-113.32)*102420,(float(n.get("lat"))-23.11)*110750)
nodes={n.get("id"):pt(n) for n in root.findall("node")}
ways={a.get("id"):([nodes[n.get("ref")]for n in a.findall("nd")],tags(a)) for a in root.findall("way")}
def bbox(p):return tuple(round(f(q))for q in zip(*p)for f in [min,max])
def center(p):
 a,b,c,d=bbox(p);return round((a+b)/2),round((c+d)/2)
if __name__=="__main__":
 for i,(p,t) in ways.items():
  name=t.get('name','')
  if (any(s in name for s in ['花城广场','大剧院','广州塔','图书馆','周大福','广东省博物','金融中心','海心沙','海心桥','猎德大桥','海印桥','广州大桥']) and ('building'in t or 'highway'not in t or 'bridge'in t)) or ('building'in t and float(t.get('height','0').split(' ')[0] or '0')>250 if t.get('height','0').replace('.','').isdigit() else False) or ('water'in t and len(p)>90):print(i,name,bbox(p),t.get('height'),t.get('building'),t.get('natural'),t.get('water'))
 for a in root.findall('relation'):
  t=tags(a)
  if any(k in t for k in ['water','building','natural']) or t.get('name') in ('海心沙','海心桥','广州塔'):print('rel',a.get('id'),t.get('name'),t.get('water'),t.get('building'),t.get('natural'),len(a.findall('member')))
 print(collections.Counter(k for p,t in ways.values() if 'building'in t for k in t).most_common(18))


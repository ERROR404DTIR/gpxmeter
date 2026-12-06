#!/usr/bin/env python3
"""Analyze GPX tracks offline."""
import argparse, math, sys, xml.etree.ElementTree as ET
from datetime import datetime
def tag(s): return s.rsplit("}",1)[-1]
def distance(a,b):
 r=6371008.8; p1,p2=map(math.radians,(a[0],b[0])); dp=math.radians(b[0]-a[0]); dl=math.radians(b[1]-a[1]); x=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
 return 2*r*math.asin(math.sqrt(x))
def analyze(path):
 root=ET.parse(path).getroot(); pts=[]
 for e in root.iter():
  if tag(e.tag)=="trkpt":
   lat,lon=float(e.attrib["lat"]),float(e.attrib["lon"])
   if not -90<=lat<=90 or not -180<=lon<=180: raise ValueError("coordinate out of range")
   d={tag(c.tag):c.text for c in e}; ele=float(d["ele"]) if d.get("ele") else None
   when=datetime.fromisoformat(d["time"].replace("Z","+00:00")) if d.get("time") else None
   pts.append((lat,lon,ele,when))
 if not pts: raise ValueError("no track points")
 dist=sum(distance(a[:2],b[:2]) for a,b in zip(pts,pts[1:])); elev=[p[2] for p in pts if p[2] is not None]; times=[p[3] for p in pts if p[3]]
 return {"points":len(pts),"distance_km":round(dist/1000,3),"elevation_gain_m":round(sum(max(0,b-a) for a,b in zip(elev,elev[1:])),1),"duration_seconds":(times[-1]-times[0]).total_seconds() if len(times)>1 else None}
def self_test():
 assert round(distance((0,0),(0,1))/1000)==111
 print("gpxmeter self-test: OK")
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("file",nargs="?"); p.add_argument("--self-test",action="store_true"); a=p.parse_args()
 if a.self_test: self_test(); return 0
 if not a.file: p.error("provide a GPX file")
 try:
  for k,v in analyze(a.file).items(): print(f"{k}: {v}")
 except (OSError,ET.ParseError,ValueError,KeyError) as e: print(f"error: {e}",file=sys.stderr); return 2
 return 0
if __name__=="__main__": sys.exit(main())

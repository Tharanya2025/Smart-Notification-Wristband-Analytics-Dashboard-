import argparse, random
from datetime import datetime,timedelta
from database import insert_readings

def generate_readings(count=200):
    start=datetime.now()-timedelta(minutes=count)
    rows=[]
    for i in range(count):
        temp=round(random.gauss(36.8,0.45),2)
        hr=int(max(45,min(140,random.gauss(78,15))))
        lat=round(11.0168+random.uniform(-.01,.01),6)
        lon=round(76.9558+random.uniform(-.01,.01),6)
        alert=hr>110 or hr<50 or temp>38
        rows.append((start+timedelta(minutes=i),temp,hr,lat,lon,alert))
    return rows

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--count",type=int,default=200)
    args=parser.parse_args()
    insert_readings(generate_readings(args.count))
    print(f"Inserted {args.count} sensor readings.")

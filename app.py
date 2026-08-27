from datetime import datetime,timedelta
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Smart Wristband Analytics",page_icon="⌚",layout="wide")
st.title("⌚ Smart Notification Wristband Analytics Dashboard")
st.caption("IoT analytics for heart rate, temperature, safety alerts and location")

def demo_data(n=300):
    rng=np.random.default_rng(42)
    times=pd.date_range(datetime.now()-timedelta(hours=5),periods=n,freq="min")
    hr=np.clip(rng.normal(78,15,n).round(),45,140).astype(int)
    temp=np.round(rng.normal(36.8,.5,n),2)
    hr[::57]=120
    temp[::83]=38.4
    df=pd.DataFrame({
        "recorded_at":times,
        "temperature_c":temp,
        "heart_rate":hr,
        "latitude":11.0168+rng.uniform(-.01,.01,n),
        "longitude":76.9558+rng.uniform(-.01,.01,n)
    })
    df["alert"]=(df.heart_rate>110)|(df.heart_rate<50)|(df.temperature_c>38)
    return df

def get_data():
    try:
        from database import load_readings
        df=load_readings(500)
        if not df.empty:
            df["recorded_at"]=pd.to_datetime(df["recorded_at"])
            return df,True
    except Exception:
        pass
    return demo_data(),False

df,connected=get_data()

a,b,c,d=st.columns(4)
a.metric("Total Readings",f"{len(df):,}")
b.metric("Average Heart Rate",f"{df.heart_rate.mean():.0f} bpm")
c.metric("Average Temperature",f"{df.temperature_c.mean():.1f} °C")
d.metric("Safety Alerts",f"{int(df.alert.sum()):,}")

st.info("PostgreSQL connected." if connected else "Demo mode: generated sensor data is being displayed.")

df=df.sort_values("recorded_at")

fig=px.line(df,x="recorded_at",y="heart_rate",title="Heart Rate Over Time")
fig.add_hline(y=110,line_dash="dash",annotation_text="High Alert Threshold")
st.plotly_chart(fig,use_container_width=True)

fig2=px.line(df,x="recorded_at",y="temperature_c",title="Temperature Over Time")
fig2.add_hline(y=38,line_dash="dash",annotation_text="Alert Threshold")
st.plotly_chart(fig2,use_container_width=True)

left,right=st.columns(2)
with left:
    st.subheader("Safety Alerts")
    st.dataframe(df[df.alert].sort_values("recorded_at",ascending=False).head(15),
                 use_container_width=True,hide_index=True)
with right:
    st.subheader("Recent Readings")
    st.dataframe(df.sort_values("recorded_at",ascending=False).head(15),
                 use_container_width=True,hide_index=True)

st.subheader("Wristband Location")
st.map(df[["latitude","longitude"]].rename(columns={"latitude":"lat","longitude":"lon"}))

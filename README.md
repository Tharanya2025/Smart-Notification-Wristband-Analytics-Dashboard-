# Smart Notification Wristband Analytics Dashboard

IoT analytics dashboard for monitoring smart-wristband heart rate, temperature, safety alerts and location.

## Tech Stack
Python, Streamlit, Pandas, NumPy, Plotly, PostgreSQL

## Quick Start
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The dashboard works immediately in **Demo Mode**, so PostgreSQL is optional.

## PostgreSQL Mode
1. Create a database named `wristband_db`.
2. Copy `.env.example` to `.env` and enter your credentials.
3. Run `python sensor_simulator.py --count 200`
4. Run `python -m streamlit run app.py`

The included sensor data is synthetic portfolio/demo data.

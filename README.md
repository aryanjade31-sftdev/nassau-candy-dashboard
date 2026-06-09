# 🍫 Nassau Candy — Smart Factory Recommendation System

**Fortune-500-grade executive analytics + AI-powered smart factory platform**
Built on 10,194 real transaction records (2024–2025).

---

## 🚀 Features

| Module | Description |
|--------|-------------|
| 📊 **Overview** | 10 KPI cards + trend, region, heatmap, ship mode |
| 📈 **Sales** | Quarterly, top states, stacked segments, customer leaderboard |
| 🍫 **Products** | Top 15, division donut, ABC Pareto, scatter plot |
| 🗺️ **Geo Intelligence** | Interactive US bubble map, YoY state growth, unit & order maps |
| 🤖 **AI Recommendations** | Dynamic product scores, logistics & regional recs, action plan |
| ⚡ **What-If Analysis** | 4 live simulators — inventory, shipping, revenue, growth |
| 📦 **Inventory** | KPIs, division breakdown, monthly trend, 6-month forecast |
| 🚚 **Logistics** | Ship mode dual-axis, regional orders, monthly volume |
| 🏭 **Factory Navigator** | Warehouse grid, product search, pick-path routing, replenishment alerts |
| 🏆 **Executive** | Scorecards, performance radar, YoY overlay, AI insights |

## ⚡ Quick Start (Local)

```bash
pip install streamlit
streamlit run app.py
# → http://localhost:8501
```

## ☁️ Deploy to Streamlit Cloud (Free, 2 min)

1. Push these files to GitHub:
   - `app.py`
   - `nassau_smart_factory_dashboard.html`
   - `requirements.txt`
   - `.streamlit/config.toml`

2. Visit **https://share.streamlit.io** → New App
3. Select repo, set **Main file = `app.py`**
4. Click **Deploy** ✅

## 🔗 Also works standalone

Just open `nassau_smart_factory_dashboard.html` directly in any browser.
No server needed — all 10,194 records are embedded and decompressed client-side.

## 🛠 Tech Stack

- **Frontend**: Vanilla JS · Chart.js 4.4 · Pako.js (gzip)
- **Deployment**: Streamlit Community Cloud
- **Data engine**: Client-side filter → group → aggregate → render
- **AI Engine**: Weighted scoring (0.5×growth + 0.3×margin + 0.2×demand)

## 📌 LinkedIn Project Caption

> Built a full-stack Smart Factory Recommendation System for Nassau Candy Distribution —
> 10 dashboard modules, live filter engine slicing 10,194 records across Year/Quarter/Region/
> Division/Ship Mode, AI Product Recommendation Engine (dynamic scoring), 4-panel What-If
> simulator, interactive US Geo Map, Warehouse Navigator with pick-path routing, and an
> Executive Scorecard with Radar chart. Deployed on Streamlit Cloud.
> Stack: JavaScript · Chart.js · Pako.js · Python · Streamlit

---

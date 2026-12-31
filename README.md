# CampaignLens | Marketing Campaign ROI Analysis

## Overview
Which marketing channels generate the most attributed revenue per rupee, and where should the next budget experiment focus? This project compares four channels across 12 simulated weeks.

## Features
- Channel and four-week period filters, KPI cards, ROAS comparison and channel table.
- Reproducible SQL aggregation and Python analysis.
- Automated checks for totals and filter logic.

## Technology Stack
Python 3 (standard library), SQLite, HTML, CSS and vanilla JavaScript. Node.js is optional for dashboard tests.

## How to Run
Open `index.html` directly in a browser. Run `python analysis.py` for the SQL and Python summaries; `python -m unittest test_analysis` and `node test.js` run checks from the project directory.

## Project Scope
The 48 rows are synthetic channel-week aggregates, not actual advertising results. Currency is INR. Revenue is attributed gross sales, not profit. No customer-level attribution, incrementality, refunds, margins or fixed costs are modeled.

| Field | Meaning |
|---|---|
| week | Simulated week, 1–12 |
| channel | Search, Social, Display or Email |
| impressions | Simulated ad exposures |
| clicks | Visits attributed to channel |
| conversions | Attributed orders |
| spend | Marketing spend in INR |
| revenue | Attributed sales in INR |

## Methods and results
ROAS = total revenue / total spend; CPA = total spend / total orders; return proxy = (revenue − spend) / spend. Ratios are calculated from summed numerators and denominators, not averaged across weeks. The overall spend is ₹717,012, revenue ₹1,786,700 and orders 1,615. Overall ROAS is 2.49× and CPA is ₹444. The return proxy is 149.19%, not true profit ROI.

| Channel | Spend | Revenue | ROAS |
|---|---:|---:|---:|
| Email | 23,070 | 365,400 | 15.84× |
| Search | 261,264 | 947,700 | 3.63× |
| Social | 295,398 | 388,800 | 1.32× |
| Display | 137,280 | 84,800 | 0.62× |

Email has the strongest simulated efficiency, while Search contributes the most revenue. Display does not recover its spend from attributed revenue. Test small budget shifts rather than assuming that returns scale linearly.

## Skills Demonstrated
Marketing KPI definition, weighted ratio aggregation, SQL grouping, Python validation, dashboard design and business recommendations.

![Channel ROAS comparison](preview.png)

See [business recommendations](business_recommendations.md) for next steps.

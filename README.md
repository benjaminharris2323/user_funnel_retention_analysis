\# User Funnel \& Retention Analysis



A product analytics project that simulates a real-world user journey to analyze funnel conversion, user retention, and behavioral differences across segments such as device type and acquisition channel.



---



\## Overview



This project demonstrates how product analysts evaluate user behavior across the lifecycle — from initial visit to long-term retention.



The analysis focuses on answering key business questions:



\- Where do users drop off in the funnel?

\- How well does the product retain users over time?

\- Which user segments perform best?

\- What actionable insights can improve growth and retention?



---



\## Real-World Context



This project simulates a common product analytics scenario for a digital product such as:



\- A SaaS platform  

\- A mobile application  

\- An e-commerce website  



Users move through a typical funnel:



1\. Visit the platform  

2\. Sign up  

3\. Activate (engage with core feature)  

4\. Purchase  



Additionally, user retention is tracked over time (Day 1, Day 7, Day 30).



This mirrors how companies evaluate:

\- Product-market fit  

\- User engagement  

\- Monetization effectiveness  

\- Growth strategy  



---



\## Methodology



\### 1. Funnel Analysis



\- Aggregated user counts at each stage:

&nbsp; - Visited → Signed Up → Activated → Purchased  

\- Calculated \*\*conversion rates between steps\*\*  

\- Identified the largest drop-off points  



---



\### 2. Device Segmentation



\- Compared funnel performance across:

&nbsp; - \*\*Desktop\*\*

&nbsp; - \*\*Mobile\*\*



\- Calculated:

&nbsp; - Step-level conversion rates

&nbsp; - Differences in user behavior by platform  



---



\### 3. Retention Analysis



\- Measured:

&nbsp; - \*\*Day 1 retention\*\*

&nbsp; - \*\*Day 7 retention\*\*

&nbsp; - \*\*Day 30 retention\*\*



\- Evaluated how user engagement declines over time  



---



\### 4. Cohort Analysis



\- Grouped users by \*\*signup month\*\*

\- Measured retention trends across cohorts  

\- Enabled comparison of user quality over time  



---



\### 5. Channel Analysis



\- Compared retention across acquisition channels:

&nbsp; - Organic  

&nbsp; - Paid  

&nbsp; - Referral  



\- Evaluated \*\*user quality by source\*\*



---



\## Results



\### Funnel Performance



| Stage | Users | Conversion |

|------|------|------------|

| Visited | 2000 | 100% |

| Signed Up | 1528 | 76.4% |

| Activated | 870 | 56.9% |

| Purchased | 185 | 21.3% |



\### Key Insight



The largest drop-off occurs between \*\*activation and purchase\*\*, indicating potential friction in converting engaged users into paying customers.



---



\## Device Insights



\### Conversion Rates by Device



| Device | Signup | Activation | Purchase |

|--------|--------|------------|----------|

| Desktop | 77.3% | 49.0% | 10.0% |

| Mobile | 75.8% | 39.7% | 8.8% |



\### Key Insight



\- Desktop users outperform mobile users across all funnel stages  

\- The largest gap occurs at the \*\*activation stage\*\*



👉 This suggests potential usability or UX issues in the mobile experience



---



\## Retention Metrics



| Metric | Value |

|-------|------|

| Day 1 Retention | 33.8% |

| Day 7 Retention | 14.9% |

| Day 30 Retention | 7.2% |



\### Key Insight



Retention follows a typical decay curve, with a significant drop after Day 1. Long-term retention is relatively low, indicating opportunities to improve user engagement.



---



\## Cohort Insights



| Month | Day 1 | Day 7 | Day 30 |

|------|------|------|--------|

| 2025-01 | 33.7% | 17.9% | 7.5% |

| 2025-02 | 34.9% | 14.3% | 6.1% |

| 2025-03 | 32.8% | 12.4% | 7.9% |



\### Key Insight



\- Cohorts show variation in retention performance  

\- Later cohorts show weaker Day 7 retention, suggesting potential product or acquisition changes impacting engagement  



---



\## Channel Insights



| Channel | Day 1 | Day 7 | Day 30 |

|--------|------|------|--------|

| Organic | 35.7% | 14.1% | 7.9% |

| Paid | 32.1% | 14.8% | 5.8% |

| Referral | 31.5% | 17.2% | 7.6% |



\### Key Insight



\- \*\*Organic users\*\* have the strongest long-term retention  

\- \*\*Paid users\*\* underperform, suggesting lower user quality  

\- \*\*Referral users\*\* show strong mid-term engagement (Day 7)



---



\## Business Implications



Based on the analysis:



\- Improve \*\*mobile onboarding and activation flow\*\*

\- Optimize the \*\*conversion from activation to purchase\*\*

\- Re-evaluate \*\*paid acquisition strategy\*\*

\- Invest in \*\*organic and referral growth channels\*\*

\- Explore features to improve \*\*long-term retention\*\*



---



\## Technologies Used



\- Python  

\- Pandas  

\- NumPy  



---



\## Project Structure



```

user\_funnel\_retention\_analysis/

├── data/

│   └── user\_funnel\_data.csv

├── src/

│   ├── generate\_data.py

│   └── funnel\_analysis.py

├── README.md

└── requirements.txt

```



---



\## How to Run



\### 1. Install dependencies

```

pip install -r requirements.txt

```



\### 2. Generate dataset

```

python src/generate\_data.py

```



\### 3. Run analysis

```

python src/funnel\_analysis.py

```



---



\## Author



Benjamin Harris


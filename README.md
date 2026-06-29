# Fractal GASA Impact Measurement Pipeline

## Project Overview

This project simulates a **Global Ads Sales Analytics (GASA) impact measurement pipeline** similar to the type of work expected in a Senior Data Engineer role supporting advertiser analytics, GTM strategy, and business impact reporting.

The goal of this project is to measure whether ads/sales programs improved advertiser performance by calculating pre-program revenue, post-program revenue, revenue lift, lift percentage, and impact status.

The pipeline also includes quarterly GTM segmentation logic, reporting-ready data marts, SLA monitoring, data quality checks, and Python-based pipeline validation automation.

---

## Business Problem

Business and GTM teams need to understand:

**Did sales or advertising programs create measurable impact for advertisers?**

This project helps answer:

* Which advertisers improved after participating in a sales program?
* Which GTM segments performed best?
* Which regions or industries showed the highest revenue lift?
* Which account owners drove stronger advertiser impact?
* Did the data pipeline run successfully and meet SLA expectations?
* Are the final reporting outputs clean, validated, and trustworthy?

---

## Key Business Logic

The pipeline follows this logic:

1. Load raw advertiser, campaign, revenue, sales program, GTM design, and pipeline run data.
2. Clean and standardize raw data in the staging layer.
3. Apply quarterly GTM design rules to assign advertisers into segments.
4. Identify eligible advertisers for each sales program based on quarter, region, and segment.
5. Calculate pre-program revenue and post-program revenue.
6. Measure revenue lift and lift percentage.
7. Classify each advertiser-program record as positive, negative, or neutral impact.
8. Create reporting-ready marts for business stakeholders.
9. Run data quality checks and pipeline SLA monitoring.
10. Use Python automation to validate pipeline outputs.

---

## Tech Stack

* PostgreSQL
* SQL
* Python
* Pandas
* psycopg2
* VS Code
* pgAdmin
* Power BI / dashboard-ready data marts

---

## Project Architecture

```text
Raw Layer
    ↓
Staging Layer
    ↓
Impact Logic Layer
    ↓
Mart Layer
    ↓
Audit + Automation Layer
```

### Raw Layer

Stores source data as received from business systems.

Tables:

* `raw.raw_advertisers`
* `raw.raw_campaigns`
* `raw.raw_sales_programs`
* `raw.raw_revenue_events`
* `raw.raw_gtm_design_rules`
* `raw.raw_pipeline_runs`

### Staging Layer

Cleans and standardizes raw source data.

Views:

* `staging.stg_advertisers`
* `staging.stg_campaigns`
* `staging.stg_sales_programs`
* `staging.stg_revenue_events`
* `staging.stg_gtm_design_rules`

### Impact Logic Layer

Applies GTM segmentation and impact measurement logic.

Views:

* `impact.int_advertiser_gtm_segment`
* `impact.int_program_eligible_advertisers`
* `impact.int_pre_post_revenue`
* `impact.int_impact_measurement`

### Mart Layer

Creates business-ready reporting outputs.

Views:

* `mart.mart_gasa_impact_summary`
* `mart.mart_advertiser_impact_detail`
* `mart.mart_gtm_segment_performance`
* `mart.mart_account_owner_performance`
* `mart.mart_pipeline_sla_monitoring`

### Audit Layer

Tracks data quality issues before outputs reach business users.

View:

* `audit.audit_data_quality_summary`

---

## KPIs Created

### Business Impact KPIs

* Total Pre Revenue
* Total Post Revenue
* Total Revenue Lift
* Average Lift Percentage
* Positive Impact Rate
* Impacted Advertisers
* Revenue Lift by GTM Segment
* Revenue Lift by Region
* Revenue Lift by Industry
* Revenue Lift by Account Owner

### Pipeline Health KPIs

* Pipeline Success / Failure Status
* SLA Compliance Status
* Pipeline Runtime
* Records Processed
* Error Message Tracking
* Data Quality Check Status

---

## Example Impact Metrics

```text
Revenue Lift = Post Revenue - Pre Revenue

Lift Percentage = (Post Revenue - Pre Revenue) / Pre Revenue * 100

Impact Status:
- Positive Impact: Post Revenue > Pre Revenue
- Negative Impact: Post Revenue < Pre Revenue
- Neutral Impact: Post Revenue = Pre Revenue
```

---

## Data Quality Checks

The audit layer checks for:

* Missing advertiser IDs
* Inactive advertisers
* Invalid campaign date ranges
* Negative revenue amounts
* Invalid GTM thresholds
* Missing pre/post revenue
* Duplicate advertiser-program records

These checks help make sure the final reporting data is accurate, consistent, and trustworthy.

---

## Python Automation

A Python script named `run_pipeline_checks.py` was created to simulate automated pipeline validation.

The script checks:

* Data quality summary
* Pipeline SLA monitoring
* GASA impact summary
* Failed checks
* SLA breaches
* Failed pipeline runs

This makes the project closer to a production-style workflow where pipeline outputs are automatically validated before being shared with stakeholders.

---

## Folder Structure

```text
fractal_gasa_impact_pipeline
│
├── data
├── sql
│   ├── 01_create_raw_tables.sql
│   ├── 02_insert_sample_data.sql
│   ├── 03_create_staging_views.sql
│   ├── 04_create_impact_views.sql
│   ├── 05_create_mart_views.sql
│   └── 06_data_quality_checks.sql
│
├── scripts
│   └── run_pipeline_checks.py
│
├── dashboard
└── README.md
```

---

## How to Run the Project

### 1. Create the PostgreSQL database

```sql
CREATE DATABASE fractal_gasa_project;
```

### 2. Create schemas

```sql
CREATE SCHEMA raw;
CREATE SCHEMA staging;
CREATE SCHEMA impact;
CREATE SCHEMA mart;
CREATE SCHEMA audit;
```

### 3. Run SQL scripts in order

```text
01_create_raw_tables.sql
02_insert_sample_data.sql
03_create_staging_views.sql
04_create_impact_views.sql
05_create_mart_views.sql
06_data_quality_checks.sql
```

### 4. Install Python packages

```bash
pip install psycopg2-binary pandas
```

### 5. Run Python validation script

From the `scripts` folder:

```bash
python run_pipeline_checks.py
```

---

## Final Interview Explanation

I built a practice GASA-style impact measurement pipeline to simulate how advertiser and sales program data can be transformed into trusted business impact reporting.

The project starts with raw advertiser, campaign, sales program, revenue, GTM design, and pipeline run data. I created separate raw, staging, impact, mart, and audit layers to make the pipeline organized and traceable.

In the staging layer, I cleaned and validated the raw data. In the impact layer, I applied quarterly GTM segmentation rules, identified eligible advertisers for sales programs, calculated pre- and post-program revenue, and measured revenue lift and lift percentage.

Then I created reporting-ready mart views for executive impact summary, advertiser-level detail, GTM segment performance, account owner performance, and pipeline SLA monitoring. I also added audit checks for data quality and a Python automation script to validate pipeline health and impact outputs.

This project helped me practice the type of responsibilities expected in a Senior Data Engineer role, including SQL pipeline design, GTM business rule handling, impact measurement logic, data mart creation, SLA monitoring, troubleshooting, and stakeholder-ready reporting.

---

## Role Relevance

This project maps closely to a Senior Data Engineer role focused on:

* GASA impact measurement pipelines
* Quarterly GTM design upgrades
* Automated impact cuts
* Reporting-ready data marts
* SQL and Python pipeline logic
* Pipeline SLA monitoring
* Data quality validation
* Stakeholder-ready analytics outputs
* Production-style troubleshooting

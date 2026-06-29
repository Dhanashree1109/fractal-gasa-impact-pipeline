import psycopg2
import pandas as pd
from datetime import datetime

DB_CONFIG = {
    "host": "localhost",
    "database": "fractal_gasa_project",
    "user": "postgres",
    "password": "PUT_YOUR_PASSWORD_HERE",
    "port": 5433
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def run_query(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def main():
    print("Starting GASA impact pipeline validation...")
    print(f"Run timestamp: {datetime.now()}")

    dq_query = """
        SELECT *
        FROM audit.audit_data_quality_summary;
    """

    sla_query = """
        SELECT *
        FROM mart.mart_pipeline_sla_monitoring;
    """

    impact_query = """
        SELECT *
        FROM mart.mart_gasa_impact_summary;
    """

    dq_results = run_query(dq_query)
    sla_results = run_query(sla_query)
    impact_results = run_query(impact_query)

    print("\nData Quality Summary:")
    print(dq_results)

    print("\nPipeline SLA Summary:")
    print(sla_results)

    print("\nGASA Impact Summary:")
    print(impact_results)

    failed_checks = dq_results[dq_results["check_status"] == "fail"]
    breached_slas = sla_results[sla_results["sla_status"].isin(["failed", "breached_sla"])]

    if not failed_checks.empty:
        print("\nWARNING: Data quality failures found:")
        print(failed_checks)
    else:
        print("\nAll critical data quality checks passed.")

    if not breached_slas.empty:
        print("\nWARNING: Pipeline SLA issues found:")
        print(breached_slas)
    else:
        print("\nAll pipeline runs met SLA.")

    print("\nPipeline validation completed.")

if __name__ == "__main__":
    main()
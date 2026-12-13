import io
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.google.cloud.hooks.bigquery import BigQueryHook
from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from datetime import datetime

def bq_to_s3():
    # 1. Query BigQuery & create DataFrame
    bq_hook = BigQueryHook(gcp_conn_id='google_cloud_default', use_legacy_sql=False)
    df = bq_hook.get_pandas_df(sql="SELECT * FROM `project.dataset.table`")
    
    # 2. Transform DataFrame
    df['processed_date'] = datetime.now().strftime('%Y-%m-%d')
    
    # 3. Convert DataFrame to CSV in memory
    csv_buffer = io.StringIO()
    df.to_csv(csv_buffer, index=False)
    
    # 4. Upload to cross-account S3 bucket
    s3_hook = S3Hook(aws_conn_id='aws_s3_target')
    s3_hook.load_string(
        string_data=csv_buffer.getvalue(),
        key='folder/output_data.csv',
        bucket_name='target-account-bucket-name',
        replace=True
    )

with DAG('bq_to_cross_account_s3', start_date=datetime(2026, 1, 1), schedule='@daily', catchup=False) as dag:
    transfer_task = PythonOperator(
        task_id='transform_and_upload',
        python_callable=bq_to_s3
    )

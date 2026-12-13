To connect Cloud Composer (GCP) to an AWS S3 bucket in another AWS account and upload a BigQuery DataFrame as a CSV, follow these 4 steps:

1. Set Up Cross-Account Access on AWS
You have two ways to authenticate:

Option A: IAM User Keys (Simplest): In the target AWS account, create an IAM User with s3:PutObject permission for that specific bucket and generate an Access Key ID and Secret Access Key.

Option B: Role Assumption / OIDC (More Secure): Create an IAM Role in the target AWS account with a trust policy allowing your GCP Service Account (via Workload Identity Federation) or an intermediate AWS account to assume it.

2. Configure the Connection in Airflow (Cloud Composer)
Go to the Airflow UI in Cloud Composer.

Navigate to Admin → Connections → + (Add a new record).

Fill in the details:

Connection Id: aws_s3_target

Connection Type: Amazon Web Services

AWS Access Key ID: (Paste your Access Key)

AWS Secret Access Key: (Paste your Secret Key)

Extra (Optional, if using Role Assumption): {"role_arn": "arn:aws:iam::<TARGET_ACCOUNT_ID>:role/<ROLE_NAME>"}

(Note: Ensure the apache-airflow-providers-amazon and s3fs PyPI packages are installed in your Composer environment).

3. Update the Target S3 Bucket Policy (Important for Cross-Account)
In the target AWS account, ensure the S3 bucket policy grants write access to the IAM User/Role you created, and set Object Ownership to Bucket owner enforced (ACLs disabled) so the target account automatically owns the uploaded CSV files.

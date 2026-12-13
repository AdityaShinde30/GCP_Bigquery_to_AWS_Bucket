# 🚀 GCP Cloud Composer to Cross-Account AWS S3 Pipeline

A guide to extracting and transforming data from **Google BigQuery** into a Pandas DataFrame inside **Cloud Composer (Apache Airflow)** and uploading it as a CSV file to an **AWS S3 bucket** located in a separate AWS account.

---

## 📋 Prerequisites

Before setting up the pipeline, ensure the following PyPI packages are installed in your **Cloud Composer** environment:
* `apache-airflow-providers-amazon`
* `s3fs`

---

## 🛠️ Step-by-Step Setup

### 1. Set Up Cross-Account Access on AWS
Choose one of the following authentication methods in the **target AWS account**:

* **Option A: IAM User Keys *(Simplest)***
  1. Create an IAM User in the target AWS account.
  2. Attach a policy granting `s3:PutObject` permission for the target S3 bucket.
  3. Generate an **Access Key ID** and **Secret Access Key**.

* **Option B: Role Assumption / OIDC *(More Secure)***
  1. Create an IAM Role in the target AWS account with write permissions to the S3 bucket.
  2. Configure the role's **Trust Policy** to allow your GCP Service Account (via Workload Identity Federation) or an intermediate AWS account to assume it.

---

### 2. Configure the Connection in Airflow (Cloud Composer)
1. Open the **Airflow UI** from your Cloud Composer environment.
2. Navigate to **Admin** $\rightarrow$ **Connections** $\rightarrow$ **`+`** *(Add a new record)*.
3. Enter the connection details:

| Field | Value |
| :--- | :--- |
| **Connection Id** | `aws_s3_target` |
| **Connection Type** | `Amazon Web Services` |
| **AWS Access Key ID** | `<YOUR_AWS_ACCESS_KEY_ID>` |
| **AWS Secret Access Key** | `<YOUR_AWS_SECRET_ACCESS_KEY>` |
| **Extra** *(Optional - for Role Assumption)* | `{"role_arn": "arn:aws:iam::<TARGET_ACCOUNT_ID>:role/<ROLE_NAME>"}` |

4. Click **Save**.

---

### 3. Update the Target S3 Bucket Settings
In the **target AWS account**, configure your S3 bucket to prevent cross-account permission issues:

* **Bucket Policy:** Ensure the policy explicitly grants `s3:PutObject` access to the IAM User or Role created in Step 1.
* **Object Ownership:** Navigate to **Permissions** $\rightarrow$ **Object Ownership** and select **Bucket owner enforced** *(ACLs disabled)*. This ensures the target AWS account automatically owns all uploaded CSV files.

> 💡 **Tip:** Always test your connection using a small dummy file before scheduling production runs to verify cross-account write permissions.

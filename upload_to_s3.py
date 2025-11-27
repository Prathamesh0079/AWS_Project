# upload_to_s3.py
import boto3

# AWS S3 bucket details
bucket_name = 'my-first-bucket-290803'   # ✅ make sure this bucket already exists in your AWS account
file_name = 'sales_cleaned.csv'          # ✅ this file should exist in your project folder
s3_key = 'sales_cleaned.csv'             # ✅ this is the name under which it will be stored in S3

# --- Add your AWS credentials here ---
aws_access_key = '	'
aws_secret_key = ''
region_name = 'ap-south-1'  # or whatever region your bucket is in

# Create the S3 client with credentials
s3 = boto3.client(
    's3',
    aws_access_key_id=aws_access_key,
    aws_secret_access_key=aws_secret_key,
    region_name=region_name
)

# Upload the file
try:
    s3.upload_file(file_name, bucket_name, s3_key)
    print(f"✅ '{file_name}' uploaded to S3 bucket '{bucket_name}' as '{s3_key}'")
except Exception as e:
    print(f"❌ Error uploading file: {e}")
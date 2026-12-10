import boto3
import os
import  pandas as pd
def read_file_from_s3():
    aws_access_key_id = os.getenv("AWS_ACCESS_KEY_ID")
    aws_secret_access_key = os.getenv("AWS_SECRET_ACCESS_KEY")
    if not aws_access_key_id or not aws_secret_access_key:
        raise ValueError("Missing AWS credentials in environment variables.")

    region = "ap-south-1"
    s3=boto3.client("s3", aws_access_key_id= aws_access_key_id, aws_secret_access_key=aws_secret_access_key,region_name=region)
    response = s3.list_buckets()
    for bucket in response['Buckets']:
        print(bucket['Name'])
    response = s3.get_object(Bucket = "avd-countries-bucket", Key = "country.csv")
    df = pd.read_csv(response['Body'])
    print(df)
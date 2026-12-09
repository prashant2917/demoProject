import boto3
import  pandas as pd
def read_file_from_s3():
    aws_access_key_id = "AKIA27I3R7U5ZRAEDEZV"
    aws_secret_access_key = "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"
    region = "ap-south-1"
    s3=boto3.client("s3", aws_access_key_id= aws_access_key_id, aws_secret_access_key=aws_secret_access_key,region_name=region)
    response = s3.list_buckets()
    for bucket in response['Buckets']:
        print(bucket['Name'])
    response = s3.get_object(Bucket = "avd-countries-bucket", Key = "country.csv")
    df = pd.read_csv(response['Body'])
    print(df)
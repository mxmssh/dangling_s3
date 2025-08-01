import re
import sys
import os
import json
import requests


def check_bucket(bucket_name):
    print("Checking", bucket_name)
    try:
        response = requests.head(f"https://s3.amazonaws.com/{bucket_name}")
        return response
    except Exception as e:
        print(str(e))
    return None


def extract_bucket_names(entry):
    all_buckets = set()
    pattern = re.compile(r's3://([a-z0-9-._]+)|'
                       r'://(?:s3\.amazonaws\.com/([^/]+)|'
                       r'(?:([^.]+(?:\.[^.]+)*)\.s3(?:\.[^/]+)?\.amazonaws\.com)/?)', re.IGNORECASE)

    for match in pattern.finditer(entry):
        bucket_name = next((g for g in match.groups() if g), None)
        if bucket_name:
            all_buckets.add(bucket_name)

    return all_buckets


for line in open(sys.argv[1], 'r').readlines():
    buckets = extract_bucket_names(line)
    for bucket_entry in buckets:
        response = check_bucket(bucket_entry)
        if response is not None and response.status_code == 404:
            print(f"Found {bucket_entry}")


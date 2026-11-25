import boto3
from datetime import datetime

s3 = boto3.client("s3", region_name="ap-southeast-2")

BUCKET = "bmw-monitoring-backups"

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

s3.upload_file(
    "/tmp/bmw-system.log",
    BUCKET,
    f"backups/system_{timestamp}.log"
)

print("Backup uploaded successfully!")

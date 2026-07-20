from google.cloud import storage

client = storage.Client()
bucket = client.bucket("mlops_project_15")

print("Bucket", bucket.name)
print("Exists", bucket.exists())
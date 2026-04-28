import requests
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("bronze-ingest-healthcare").getOrCreate()

csv_url = "https://hrzgopdagzajmyoeapnk.supabase.co/storage/v1/object/sign/Health-care/healthcare_dataset.csv?token=eyJraWQiOi..."

# 👉 dùng DBFS path cho Databricks
local_path = "/dbfs/tmp/healthcare_dataset.csv"

bronze_path = "dbfs:/tmp/bronze/healthcare_dataset"

# =========================
# STEP 1: Download file
# =========================
response = requests.get(csv_url, timeout=60)

if response.status_code != 200:
    raise Exception(f"Download failed: {response.status_code}")

with open(local_path, "wb") as f:
    f.write(response.content)

print("✅ Download thành công")

# =========================
# STEP 2: Read CSV bằng Spark
# =========================
df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .option("multiLine", True) \
    .option("escape", "\"") \
    .csv("dbfs:/tmp/healthcare_dataset.csv")

print("✅ Read CSV thành công")

# =========================
# STEP 3: Write Bronze (Delta)
# =========================
df.write \
    .format("delta") \
    .mode("overwrite") \
    .save(bronze_path)

print("✅ Bronze layer ready")
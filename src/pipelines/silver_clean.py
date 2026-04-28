from utils.spark import get_spark
from transformations.cleaning import clean_users
from transformations.validation import split_valid_invalid

spark = get_spark("silver-clean")

bronze_path = "/mnt/bronze/users"
silver_path = "/mnt/silver/users"
quarantine_path = "/mnt/quarantine/users"

df = spark.read.format("delta").load(bronze_path)

df = clean_users(df)

df_valid, df_invalid = split_valid_invalid(df)

# write valid
df_valid.write.format("delta").mode("overwrite").save(silver_path)

# write invalid
df_invalid.write.format("delta").mode("append").save(quarantine_path)
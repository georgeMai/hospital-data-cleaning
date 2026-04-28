from pyspark.sql import SparkSession
from pyspark.sql.functions import count, avg

spark = SparkSession.builder.appName("gold-aggregate").getOrCreate()

silver_path = "/mnt/silver/users"
gold_path = "/mnt/gold/users_summary"

df = spark.read.format("delta").load(silver_path)

# Example: aggregate
df_gold = df.groupBy("age").agg(
    count("*").alias("total_users"),
    avg("age").alias("avg_age")
)

df_gold.write \
    .format("delta") \
    .mode("overwrite") \
    .save(gold_path)

print("✅ Gold layer done")
from pyspark.sql.functions import col, lower, trim, row_number
from pyspark.sql.window import Window

def clean_users(df):
    # normalize
    df = df.withColumn("email", lower(trim(col("email"))))

    # deduplicate
    window = Window.partitionBy("user_id").orderBy(col("created_at").desc())
    df = df.withColumn("rn", row_number().over(window)) \
           .filter(col("rn") == 1) \
           .drop("rn")

    return df
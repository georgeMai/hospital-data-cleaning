from pyspark.sql.functions import col

def split_valid_invalid(df):
    df_valid = df.filter(
        (col("age") >= 0) &
        (col("age") <= 100) &
        (col("email").contains("@"))
    )

    df_invalid = df.subtract(df_valid)

    return df_valid, df_invalid
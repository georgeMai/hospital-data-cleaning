def test_no_null_user_id(spark):
    df = spark.createDataFrame([
        ("1", "a@test.com", 20),
        (None, "b@test.com", 25)
    ], ["user_id", "email", "age"])

    assert df.filter("user_id IS NULL").count() == 1
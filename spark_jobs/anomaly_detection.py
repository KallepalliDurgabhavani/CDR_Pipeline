from pyspark.sql.functions import mean, stddev, col

df = spark.read.csv("data/cdr_data.csv", header=True, inferSchema=True)

stats = df.groupBy("caller_id").agg(
    mean("duration_sec").alias("mean"),
    stddev("duration_sec").alias("stddev")
)

joined = df.join(stats, "caller_id")

anomalies = joined.filter(
    abs(col("duration_sec") - col("mean")) > 3 * col("stddev")
)

anomalies.write.csv("output/anomalous_call_detection", header=True)
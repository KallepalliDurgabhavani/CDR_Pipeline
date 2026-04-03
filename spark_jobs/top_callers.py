from pyspark.sql import SparkSession
from pyspark.sql.functions import sum

spark = SparkSession.builder.appName("TopCallers").getOrCreate()

df = spark.read.csv("data/cdr_data.csv", header=True, inferSchema=True)

result = df.groupBy("caller_id") \
           .agg(sum("charge_amount").alias("total_spend")) \
           .orderBy("total_spend", ascending=False) \
           .limit(100)

result.write.csv("output/top_callers_by_spend", header=True)
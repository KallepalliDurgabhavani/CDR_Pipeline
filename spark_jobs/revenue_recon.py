from pyspark.sql.functions import sum

df = spark.read.csv("data/cdr_data.csv", header=True, inferSchema=True)

result = df.agg(sum("charge_amount"))

result.write.csv("output/revenue_reconciliation")
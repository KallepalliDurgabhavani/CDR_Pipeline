from pyspark.sql.functions import hour

df = spark.read.csv("data/cdr_data.csv", header=True, inferSchema=True)

df = df.withColumn("hour", hour("timestamp"))

result = df.groupBy("tower_id", "hour").count()

result.write.csv("output/tower_utilization_heatmap", header=True)
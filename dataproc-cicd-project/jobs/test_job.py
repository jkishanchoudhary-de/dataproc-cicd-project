from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("test_gcs").getOrCreate()

# Read CSV from GCS
df = spark.read.format("csv").option("header", True).load("gs://dataproc-gds-learning/telecom.csv")

# Show top 5 rows
df.show(5)

spark.stop()
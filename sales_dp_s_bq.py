from pyspark.sql import SparkSession

spark=SparkSession.builder \
        .appName("sales_s_bq") \
        .getOrCreate()

#read data from GCS
df_load=spark.read.format("csv").option("header",True).load("gs://dataproc-gds-learning/telecom.csv")

df_load.show(10,False)

#create duplicate manually

df_dup=df_load.unionByName(df_load)

df_dup.show(20,False)

#ETL dedup

df_de_dup=df_dup.dropDuplicates()

# write in location and BQ

#GCS write

df_de_dup.write.format("csv").option("header",True).save("gs://dataproc-gds-learning/telecom_transformed")

#BQ write

df_de_dup.write.format("bigquery").option("table","Kishan-learning-project-1.dataproc_gds.teleco_transformed").option("temporaryGcsBucket","dataproc-temp-gds").mode("overwrite").save()

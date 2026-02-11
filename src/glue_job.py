# AWS Glue PySpark ETL Job

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ETL Pipeline").getOrCreate()

# Example transformation logic
df = spark.read.csv("s3://your-bucket/raw/sample_data.csv", header=True)
df_cleaned = df.dropna()

df_cleaned.write.mode("overwrite").parquet("s3://your-bucket/processed/")

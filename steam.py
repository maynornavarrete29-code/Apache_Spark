from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Honduras Census Analysis") \
    .getOrCreate()

df = spark.read.csv(
    "steam_games_dataset.csv",
    header=True,
    inferSchema=True
)

df.show(10)
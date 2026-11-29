from pyspark.sql import SparkSession
from pyspark.sql.functions import broadcast

spark = SparkSession.builder.config("spark.sql.adaptive.enabled", "true").getOrCreate()

# Setup DataFrames
customers = spark.createDataFrame([
    Row(customer_id=1, name='Alice'),
    Row(customer_id=2, name='Bob'),
    Row(customer_id=3, name='Cathy')
])

orders = spark.createDataFrame([
    Row(order_id=101, customer_id=1, amount=250),
    Row(order_id=102, customer_id=1, amount=300),
    Row(order_id=103, customer_id=2, amount=150),
    Row(order_id=104, customer_id=3, amount=400),
    Row(order_id=105, customer_id=3, amount=500),
    Row(order_id=106, customer_id=3, amount=450)
])

# TODO: Join customers and orders using broadcast to optimize for performance
# Use AQE to handle skew in the join

df_result = orders.join(broadcast(customers),orders.customer_id == customers.customer_id)
df_result = df_result.select(orders.customer_id,'order_id','amount','name')  # replace this line
df_result.show()

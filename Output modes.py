Output modes in spark are of two types:
complete(): coomplete mode always return all the results when we append new records in the table
update(): update mode returns the updated records when we append new values in the table


#append mode
df.writestream.format("delta")\
    .outputMode("append")\
    .option("checkpointLocation", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/checkpoint")\
        .option("path", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/employees")\
                .start()

#complete mode
df.writestream.format("delta")\
    .outputMode("complete")\
    .option("checkpointLocation", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/checkpoint")\
        .option("path", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/employees")\
                .start()

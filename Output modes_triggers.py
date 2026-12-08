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

triggers are of multiple types in spark:

#Default: it will trigger the job in default timings
df.writestream.format("delta")\
    .outputMode("append")\
    .option("checkpointLocation", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/checkpoint")\
        .option("path", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/employees")\
            .trigger(once=True)\
                .start()
#processingTime: user has to provide the interval on which the job will be trigger 
df.writestream.format("delta")\
    .outputMode("append")\
    .option("checkpointLocation", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/checkpoint")\
        .option("path", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/employees")\
            .trigger(processingTime='5 seconds')\
                .start()

#continious: the streamming of jobs will be done without creating micro batches insteated 
we have to give a interval on which the source file will be written with the job status and checkpoint
df.writestream.format("delta")\
    .outputMode("append")\
    .option("checkpointLocation", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/checkpoint")\
        .option("path", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/employees")\
            .trigger(continious='1 second')\
                .start()

#once: it will trigger the job once and will stop the streaming procedure. It works on the beginning of streaming
df.writestream.format("delta")\
    .outputMode("append")\
    .option("checkpointLocation", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/checkpoint")\
        .option("path", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/employees")\
            .trigger(once=True)\
                .start()

#availableNow: it process the data in microbatches and is performed once when the loading is finished
df.writestream.format("delta")\
    .outputMode("append")\
    .option("checkpointLocation", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/checkpoint")\
        .option("path", "/Volumes/spark_job_stage_creation/spark_classes/spark_volume/employees")\
            .trigger(availableNow=True)\
                .start()

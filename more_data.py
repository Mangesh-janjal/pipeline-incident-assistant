from pathlib import Path

# pipeline | error | cause | fix | prevention
data = """
sales_report|Report totals do not match the source.|A join created extra rows.|Correct the join keys.|Compare row counts after joins.
customer_sync|Null values in a mandatory column.|The source sent blank emails.|Filter and report the blank rows.|Add a not-null check.
spark_transform|Out of memory error in Spark.|One key had too much data.|Repartition and handle skew.|Monitor partition sizes.
api_ingest|API returned error 429.|Too many requests were sent.|Wait and retry the calls.|Add rate limiting.
warehouse_load|Permission denied on target table.|The role lost write access.|Restore the required permission.|Review access after changes.
s3_ingest|Access key expired.|The credential was not rotated.|Update the stored secret.|Use temporary role credentials.
dbt_build|dbt uniqueness test failed.|A model produced repeated keys.|Fix the model logic.|Run tests before release.
airflow_daily|Task did not start on schedule.|The DAG was paused.|Enable the DAG and rerun.|Alert on missed runs.
cdc_load|Deleted rows still appear in the target.|Delete events were ignored.|Apply deletes in the merge.|Reconcile source and target.
archive_job|Disk has no free space.|Old temporary files piled up.|Remove unneeded files and rerun.|Set a cleanup policy.
"""

for number, line in enumerate(data.strip().splitlines(), start=6):
    pipeline, error, cause, fix, prevention = line.split("|")
    Path(f"data/error_{number:03}.txt").write_text(
        f"Incident ID: INC-{number:03}\nPipeline: {pipeline}\nError: {error}\n"
        f"Cause: {cause}\nFix: {fix}\nPrevention: {prevention}\n",
        encoding="utf-8",
    )
    print(f"Created INC-{number:03}")
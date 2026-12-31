from pathlib import Path

incidents = [
    ("002", "customer_load", "Duplicate customer records found.", "The job ran twice.", "Remove duplicates using customer_id.", "Use MERGE instead of plain inserts."),
    ("003", "orders_load", "Database connection timed out.", "The database was busy.", "Rerun the job after some time.", "Add automatic retries."),
    ("004", "inventory_load", "Source file not found.", "The file arrived late.", "Rerun after the file arrives.", "Check for the file before starting."),
    ("005", "payments_load", "Invalid date format.", "The source changed the date format.", "Update the date conversion rule.", "Validate dates before loading."),
]

for number, pipeline, error, cause, fix, prevention in incidents:
    text = f"""Incident ID: INC-{number}
Pipeline: {pipeline}
Error: {error}
Cause: {cause}
Fix: {fix}
Prevention: {prevention}
"""
    Path(f"data/error_{number}.txt").write_text(text, encoding="utf-8")
    print(f"Created error_{number}.txt")
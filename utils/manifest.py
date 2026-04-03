import json, time

def write_manifest(job_name, input_path, output_path, input_count, output_count):
    manifest = {
        "job_name": job_name,
        "run_id": str(int(time.time())),
        "execution_timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "input_path": input_path,
        "output_path": output_path,
        "input_record_count": input_count,
        "output_record_count": output_count,
        "status": "SUCCESS"
    }

    with open(f"{output_path}/_MANIFEST.json", "w") as f:
        json.dump(manifest, f, indent=4)
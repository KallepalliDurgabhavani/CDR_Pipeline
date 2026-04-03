#!/bin/bash

QUERY=$1

case $QUERY in
  top_callers)
    spark-submit spark_jobs/top_callers.py
    ;;
  tower_heatmap)
    spark-submit spark_jobs/tower_heatmap.py
    ;;
  anomalous_calls)
    spark-submit spark_jobs/anomaly_detection.py
    ;;
  revenue_recon)
    spark-submit spark_jobs/revenue_recon.py
    ;;
  *)
    echo "Invalid query"
    ;;
esac
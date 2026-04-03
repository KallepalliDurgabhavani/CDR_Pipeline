#!/bin/bash

OUTPUT="data/cdr_data.csv"
> $OUTPUT

echo "caller_id,receiver_id,duration_sec,tower_id,timestamp,call_type,charge_amount" >> $OUTPUT

WHale="9999999999"

for i in {1..2000000}
do
  if [ $i -le 200000 ]; then
    CALLER=$WHale   # 10% skew
  else
    CALLER=$((RANDOM%9000000000+1000000000))
  fi

  RECEIVER=$((RANDOM%9000000000+1000000000))
  DURATION=$((RANDOM%500+1))
  TOWER="T$((RANDOM%100))"
  TIME=$(date -u +"2026-04-%dT%H:%M:%SZ")
  TYPE="VOICE"
  CHARGE=$(echo "scale=2; $DURATION * 0.05" | bc)

  echo "$CALLER,$RECEIVER,$DURATION,$TOWER,$TIME,$TYPE,$CHARGE" >> $OUTPUT
done
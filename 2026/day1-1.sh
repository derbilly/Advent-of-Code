#!/usr/bin/env bash
input_file=$1
sort $input_file | uniq -c | sort -r | awk 'BEGIN {prod=1} NR < 4 {prod *= $2} END {print prod}'

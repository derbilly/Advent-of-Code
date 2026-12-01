#!/usr/bin/env bash
file_input=$1
paste <(awk '{print $1 | "sort"}' $file_input) <(awk '{print $2 | "sort"}' $file_input) | awk '{sum += ($2-$1<0 ? $1-$2 : $2-$1)} END {print sum}'

#!/usr/bin/env bash
file_input=$1
paste <(awk '{print $1}' $file_input | sort) <(awk '{print $2}' $file_input | sort) | awk '{sum += ($2-$1<0 ? $1-$2 : $2-$1)} END {print sum}'

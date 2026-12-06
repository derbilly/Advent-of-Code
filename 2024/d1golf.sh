#!/usr/bin/env bash
paste <(awk '{print $1}' $1|sort) <(awk '{print $2}' $1|sort)|awk '{s+=($2-$1<0?$1-$2:$2-$1)} END {print s}'

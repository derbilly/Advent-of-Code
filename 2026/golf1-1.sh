#!/usr/bin/env bash
sort|uniq -c|sort|tail -3|awk '$0=$2'|paste -sd '*'|bc

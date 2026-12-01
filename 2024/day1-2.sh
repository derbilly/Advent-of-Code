#!/usr/bin/env bash
file_input=$1
score=0
while read -r num id; do
    #echo "id$id: $num occurances"
    num_similar=$(awk -v id=$id '$2==id {sum+=1} END {print sum}' $file_input)
    #echo "id:$id $num $num_similar"
    (( score += num_similar * num * id ))
done < <(awk '{print $1}' $file_input | sort | uniq -c)
echo "final score is $score!"


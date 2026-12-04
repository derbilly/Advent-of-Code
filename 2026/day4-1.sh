#!/usr/bin/env bash

total_instructions=0
while IFS= read -r barcode || [[ -n "$barcode" ]]; do
    # echo "$barcode"
    for ((num_inst = 1; num_inst < ${#barcode}; num_inst++)); do
        # echo "checking $num_inst"
        printf -v guess '%*s' $num_inst ''
        guess="${guess// /?}"
        guessed=1
        # echo "guess = $guess"
        for ((bci = 0; bci < ${#barcode}; bci++)); do
            ((gi = bci % num_inst))
            # echo "bci:$bci gi:$gi"
            if [[ ${barcode:bci:1} == '?' ]]; then
                # echo "got ? i=$bci ${barcode:bci:1} ${guess:gi:1}"
                continue
            elif [[ "${barcode:bci:1}" == "${guess:gi:1}" ]]; then
                # echo "it matched  i=$bci ${barcode:bci:1} ${guess:gi:1}"
                continue
            elif [[ ${guess:gi:1} == '?' ]]; then
                # echo "setting <${guess:0:gi}><${barcode:bci:1}><${guess:gi+1}>"
                # echo " i=$bci ${barcode:bci:1} ${guess:gi:1}"
                guess="${guess:0:gi}${barcode:bci:1}${guess:gi+1}"
                # echo "new guess = $guess"
            else
                # echo "N:$num_inst '$guess' failed;  i=$bci ${barcode:bci:1} ${guess:gi:1}"
                guessed=0
                break
            fi
        done
        if [[ $guessed -eq 1 ]]; then
            # echo "N:$num_inst '$guess' succeeded"
            (( total_instructions += num_inst ))
            break
        # else
            # echo "N:$num_inst '$guess' failed"
        fi
    done
    if [[ $guessed -eq 0 ]]; then
        # echo "Needed full set of instructions :("
        (( total_instructions += ${#barcode} ))
    fi

done
echo "$total_instructions total instructions"


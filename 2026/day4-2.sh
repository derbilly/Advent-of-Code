#!/usr/bin/env bash
total_instructions=0

IFS= read -r -d '' barcodestr
barcodestr=${barcodestr//$'\n'/}
barcode=()
for (( i=0; i<${#barcodestr}; i++ )); do
  barcode+=("${barcodestr:$i:1}")
done
for ((num_inst = 1; num_inst < ${#barcode[@]}; num_inst++)); do
    guess=()
    for (( i=0; i<num_inst; i++ )); do
        guess+=("?")
    done
    guessed=1

    for ((bci = 0; bci < ${#barcode[@]}; bci++)); do
        ((gi = bci % num_inst))
        if [[ ${barcode[bci]} == '?' ]]; then
            continue
        elif [[ "${barcode[bci]}" == "${guess[gi]}" ]]; then
            continue
        elif [[ ${guess[gi]} == '?' ]]; then
            guess[$gi]="${barcode[bci]}"
        else
            guessed=0
            break
        fi
    done

    if [[ $guessed -eq 1 ]]; then
        (( total_instructions += num_inst ))
        break
    fi
done
if [[ $guessed -eq 0 ]]; then
    (( total_instructions += ${#barcode} ))
fi

echo "$total_instructions total instructions"


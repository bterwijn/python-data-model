#!/bin/bash

find . -type f -name 'run_*.py' -print0 |
while IFS= read -r -d '' file
do
    echo "run: $file"
    path="${file%/*}"
    name="${file##*/}"
    name_txt="${name%.*}.txt"
    name_txt="${name_txt#run_}" # remove run_ prefix

    (
        cd "$path" || exit 1
        python "$name" > "$name_txt"

        # Remove empty output file
        if [ ! -s "$name_txt" ]; then
            rm -f "$name_txt"
        fi
    )
done

#!/bin/bash

find . -type f -name 'run_*.py' -print0 |
while IFS= read -r -d '' file
do
    echo "run: $file"
    path="${file%/*}"
    name="${file##*/}"

    (cd "$path" && python "$name")
done

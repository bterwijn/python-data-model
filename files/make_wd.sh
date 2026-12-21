#!/bin/bash

python_files=$(find . -name '*.py' ! -name '__init__.py' ! -name '*_wd.py' ! -name 'run_*.py' !  -name 'challenge*.py')

remove_lines=(
    "import memory_graph"
    "mg.render"
    "mg.show"
)

for file in $python_files
do
    extension="${file##*.}"
    filename="${file%.*}"
    out="${filename}_wd.${extension}"
    echo "wd: $file => $out"
    grep -Fv -f <(printf '%s\n' "${remove_lines[@]}") "$file" > "$out"
done

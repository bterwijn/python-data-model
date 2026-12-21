#!/bin/bash

find . -type f -iname '*.png' ! -iname '*-dark.png' -exec bash -c '
    for file in "$@"; do
    	dark_file=${file%.*}-dark.png
	echo "dark: $dark_file"
        cp "$file" "$dark_file"
    done
' _ {} +

#!/bin/bash

find . -type f -iname '*.png' ! -iname '*-dark.png' -exec bash -c '
    for file in "$@"; do
        cp "$file" "${file%.*}-dark.png"
    done
' _ {} +

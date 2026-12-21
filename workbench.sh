#!/bin/bash

sudo docker run --rm -it \
    --user "$(id -u):$(id -g)" \
    -e HOME=/home/rstudio \
    -v "$PWD:/lesson" \
    -w /lesson \
    -p 127.0.0.1:4321:4321 \
    --entrypoint R \
    carpentries/workbench-docker:latest \
    -e 'sandpaper::serve(host="0.0.0.0", port=4321, quiet=FALSE)'

#!/bin/bash

find . -type f -iname '*.png' -exec mogrify -channel RGB -negate +channel {} +

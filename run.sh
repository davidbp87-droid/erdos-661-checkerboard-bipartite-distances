#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 code/generate.py
nice -n 10 python3 code/verify.py

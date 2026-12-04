#!/bin/bash
exec python3 "$(dirname "$0")/wait-tools.py" cloud "$@"

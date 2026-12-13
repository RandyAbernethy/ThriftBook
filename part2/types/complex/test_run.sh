#!/bin/sh
set -eu
ant
ant -Darg0=write -Darg1=bmp run
ant -Darg0=read run

thrift --gen py radio_observation.thrift
uv run disk_ser.py

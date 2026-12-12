#!/bin/sh
set -eu
ant
ant -Darg0=Halibut run
ant -Darg0=Salmon run

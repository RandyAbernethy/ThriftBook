#!/bin/sh
set -eu
ant
ant runTransExcepPass
ant -Darg0=BlowUp runTransExcepFail

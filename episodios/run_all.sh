#!/bin/bash
for e in "$@"; do ./run_ep.sh $e > /tmp/run_$e.log 2>&1 || echo "FAIL $e" >> /tmp/run_all.log; echo "done $e" >> /tmp/run_all.log; done

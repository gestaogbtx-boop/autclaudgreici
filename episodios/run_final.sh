#!/bin/bash
# renderiza cada episódio e coloca a capa nos primeiros 0,3 s
for e in "$@"; do ./run_ep.sh $e > /tmp/run_$e.log 2>&1 && ./addcover.sh $e >> /tmp/run_$e.log 2>&1 && echo "done $e" >> /tmp/final.log || echo "FAIL $e" >> /tmp/final.log; done
echo ALLDONE >> /tmp/final.log

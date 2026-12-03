# Relay progress: settling mutation survivors, lane 12

Lane 1's batches 40 to 43 (docs/relay/batch-N.txt, keeping lane 1's numbers), split off lane 9 on Dec 3 to run alongside it: areas giving (`ui/giving.py`) and loans, whole functions of about 40 survivors, from the round's starting records (PR #704). Branched from main 53667d31 (the speed fix). Its tests go in test files of its own (lane 9 keeps `test_giving_edges.py` and the files it made), so the branches merge cleanly. One agent at a time; the coordinator checks each batch before the next starts. Proofs on donclaudio777/MoolaKata.

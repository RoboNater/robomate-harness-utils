#!/bin/bash
watch -n 60 'echo "$(date)\n"--------------------------"\n$(python3 ./quota.py -c -p claude,codex,antigravity,go)\n" | tee -a log.quota.log'

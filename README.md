# colorlog-py
Colorize log output: levels, timestamps, IPs, URLs, custom highlights.
```bash
cat app.log | python colorlog.py
python colorlog.py server.log -f                  # Follow mode
python colorlog.py app.log -H "timeout"           # Highlight pattern
tail -f /var/log/syslog | python colorlog.py
```
## Zero dependencies. Python 3.6+.

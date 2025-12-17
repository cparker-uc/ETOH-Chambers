# Ethanol Vapor Chamber System

### I'm adapting this from a system built for the Timme Lab by someone else (sorry whoever built it, I don't know your name)

I've taken all of the relevant files from the Ubuntu machine that was running the vapor chambers, and created a Dockerfile so
we can install this easily on Windows (to make things more streamlined for non-computer-people in the lab).

Just clone the repo to the machine where you want to run everything, and use Docker to build:
```
docker build -t etoh .
docker run -d -p 8080:80 etoh
```
This will host the Apache server on port 8080 of the local machine, and you can just access it through a web browser via IP and port.

The system uses cron to run a Python script every 5 minutes during work hours, recording various data from the system. If it
detects low noise levels for a prolonged period, it should email the addresses listed in ETOH/bash_script/ETOH_microphone_down_email_list.txt
(but I have yet to test this functionality).

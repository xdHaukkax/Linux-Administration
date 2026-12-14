# TCP Logger – Week 7

## Overview

This project implements a TCP logging service using Node.js, systemd and AppArmor.

The service listens for incoming TCP connections on port `31234` and writes received messages to a log file with timestamps.

## Features

- TCP server implemented with Node.js.
- Dedicated system user: `tcplogger`.
- Runs as a systemd service.
- Starts automatically at boot.
- AppArmor profile running in enforce mode.
- Logs messages to `/var/log/tcp-logger/access.log`.
- Restricted file system access using systemd security settings.

## Project files

- `tcp-logger.js` – Node.js TCP server.
- `tcp-logger.service` – systemd service configuration.
- `tcp-logger.apparmor` – AppArmor security profile.

## Configuration

| Setting | Value |
|---|---|
| Service name | tcp-logger |
| TCP port | 31234 |
| Service user | tcplogger |
| Application directory | /opt/tcp-logger |
| Log directory | /var/log/tcp-logger |
| Log file | /var/log/tcp-logger/access.log |

## Testing

The service can be checked with:

```bash
sudo systemctl status tcp-logger
```

Send a test message:

```bash
printf 'TCP logger test\n' > /dev/tcp/127.0.0.1/31234
```

Check the log:

```bash
sudo tail -n 5 /var/log/tcp-logger/access

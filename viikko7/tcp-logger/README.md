# TCP Logger – Week 7

## Overview

This project implements a restricted TCP logging service using Node.js, systemd and AppArmor.

The service listens for incoming TCP connections on port `31234` and appends received messages to a log file with timestamps.

## Features

- TCP server implemented with Node.js.
- Dedicated system user: `tcplogger`.
- Runs as a systemd service.
- Starts automatically at boot.
- AppArmor profile running in enforce mode.
- Log file protected with the Linux append-only attribute (`chattr +a`).
- Restricted filesystem access using systemd security settings.
- Graceful service shutdown using SIGTERM.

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

## Security

The service runs as an unprivileged user and uses an AppArmor profile in enforce mode.

The log file has the append-only attribute enabled:

```bash
sudo chattr +a /var/log/tcp-logger/access.log
```

This prevents existing log contents from being overwritten or the file from being truncated.

The systemd service also uses `ProtectSystem=strict`, `ProtectHome=true` and `NoNewPrivileges=true`.

## Testing

Check the service status:

```bash
sudo systemctl status tcp-logger
```

Send a test message:

```bash
printf 'TCP logger test\n' > /dev/tcp/127.0.0.1/31234
```

Check the log:

```bash
sudo tail -n 5 /var/log/tcp-logger/access.log
```

Check the append-only attribute:

```bash
sudo lsattr /var/log/tcp-logger/access.log
```

Test that overwriting the log is denied:

```bash
sudo sh -c 'echo "Overwrite test" > /var/log/tcp-logger/access.log'
```

Expected result:

```text
Operation not permitted
```

Test graceful shutdown:

```bash
sudo systemctl stop tcp-logger
sudo systemctl start tcp-logger
```

## Result

The TCP logging service runs as a dedicated system user, is confined by AppArmor and systemd security settings, and protects its log file against overwriting using the append-only filesystem attribute.


---

## Screenshots and Verification

The following screenshots demonstrate the functionality and security of the TCP Logger service.

### 1. TCP Logger Service

![TCP Logger Service](Näyttökuva%202026-12-14%20215217.png)

### 2. AppArmor Security

![AppArmor Security](Näyttökuva%202026-12-14%20215226.png)

### 3. File Append-Only Protection

![Append-only Protection](Näyttökuva%202026-12-14%20215235.png)

### 4. TCP Logging Test

![TCP Logging Test](Näyttökuva%202026-12-14%20215241.png)

### 5. Overwrite Protection

![Overwrite Protection](Näyttökuva%202026-12-14%20215248.png)

### 6. Additional Verification

![Additional Verification](Näyttökuva%202026-12-14%20215337.png)

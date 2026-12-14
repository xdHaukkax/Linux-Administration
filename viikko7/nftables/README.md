# nftables Firewall – Week 7

## Overview

This exercise demonstrates firewall rules using nftables on the Linux server.

A separate nftables table named `week7_test` was created to test firewall rules without modifying Docker-managed firewall tables.

## Environment

| Setting | Value |
|---|---|
| Firewall | nftables |
| nftables version | 1.1.6 |
| SSH port | 22 |
| Test port | 31235 |
| Table | inet week7_test |

## Firewall rules

The configuration is stored in `week7-test.nft`.

- SSH traffic on TCP port 22 is accepted.
- TCP traffic on port 31235 is dropped.
- The default input policy is accept.

## Security considerations

The server runs Docker, which manages its own firewall rules through iptables-nft.

To avoid disrupting Docker networking and existing services, the exercise uses a separate nftables table instead of flushing the complete ruleset.

## Testing

Check the configuration syntax:

```bash
sudo nft -c -f viikko7/nftables/week7-test.nft
```

Load the rules:

```bash
sudo nft -f viikko7/nftables/week7-test.nft
```

Display the active rules:

```bash
sudo nft list table inet week7_test
```

Test the blocked port:

```bash
timeout 3 bash -c 'echo test > /dev/tcp/127.0.0.1/31235'
```

Check packet counters:

```bash
sudo nft list table inet week7_test
```

The packet counter for port 31235 increased, confirming that the traffic was dropped.

## Result

The nftables test rules were successfully loaded and tested. TCP traffic to port 31235 was blocked, while SSH traffic on port 22 remained allowed by the test rule.

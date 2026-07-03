# Ping Sweep

Discover which hosts are up on a subnet. Pings every address in a CIDR range in
parallel and lists the responders. Cross-platform (wraps the OS `ping`), pure
standard library.

## Usage
```bash
python pingsweep.py 192.168.1.0/24
python pingsweep.py 10.0.0.0/28 -t 100
```

## Example
```
Sweeping 192.168.1.0/24 — 254 hosts (64 threads)

  192.168.1.1    is up
  192.168.1.10   is up
  192.168.1.42   is up

3 host(s) alive.
```

Handy first step for mapping a lab network. Only sweep networks you're allowed to.
